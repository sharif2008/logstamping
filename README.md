# LogStamping

**A blockchain-based log auditing approach for large-scale systems**

LogStamping makes log files tamper-evident. Log lines are grouped into chunks of
*N* lines, the SHA-256 hash of each chunk is recorded on a private Ethereum network
that uses Clique Proof-of-Authority (PoA) consensus, and a log file is later verified
by recomputing the chunk hashes and checking them against the blockchain.
Only hashes are stored on-chain, never the log content itself.

This repository contains the prototype implementation, the network configuration,
and the raw results of the experiments reported in the paper.

> Md Shariful Islam and M. Sohel Rahman, *LogStamping: A Blockchain-Based Log
> Auditing Approach for Large-Scale Systems*.
> Preprint: [arXiv:2505.17236](https://arxiv.org/abs/2505.17236)

---

## Repository structure

| Path | Purpose |
|---|---|
| `contracts/Logger.sol` | Smart contract. `set(hash)` records a chunk hash; `get(hash)` returns whether it was recorded |
| `contracts/Logger_sol_Logger.abi`, `.bin` | Compiled contract |
| `deploy.py` | Compiles (`py-solc-x`, solc 0.8.10) and deploys the contract; writes `build/abi.txt` and `build/address.txt` |
| `load-js.py` | Deploys from a prebuilt ABI and bytecode (`build/abi.txt`, `build/bin.txt`) |
| `hardhat/` | Alternative: local Hardhat node and a Node.js compile-and-deploy script (`solc-deploy.js`) |
| `geth/genesis.json` | Genesis block of the private Clique PoA network (chain ID 2041, block period 0) |
| `geth/Installation.txt` | Notes for initializing and running the Geth nodes |
| `loader-c1.py`, `loader-c5.py`, `loader-c10.py`, `loader-c20.py` | **Ingestion**: read `app.log`, hash every chunk of N = 1, 5, 10, 20 lines, and record each hash in one transaction |
| `next-loader-c1.py`, `next-loader-20.py` | Ingestion variants used for the large-dataset runs (non-blocking queue reads) |
| `verifer.py`, `next-verifier.py` | **Verification**: regroup `app.log` into chunks of N lines and check each chunk hash on-chain |
| `next-verifier-m.py` | Verification of a deliberately modified copy of the log (tamper test) |
| `web3_utils.py` | Connection, contract loading, hashing (`new_transaction`, `verify_data`, `raw_transaction`) |
| `utils.py`, `constants.py` | Helpers: report writing, Geth data-directory size, paths (`REPORT_PATH`, `GETH_DATA_PATH`) |
| `raw/` | Baseline that stores **raw log lines** on-chain (`raw/Logger.sol`, `raw/loader-c1.py`) for the storage comparison |
| `fake-logger.py` | Synthetic log generator (Faker); writes `fake.log` |
| `tail.py`, `file-watch.py` | Prototypes for following a growing log file |
| `test-next-loader.py`, `multithreading-queue.py`, `loader.py` | Development and test scripts |
| `results/` | Raw outputs of all experiments (see below) |
| `images/network.png` | Screenshot of the network dashboard during the experiments |

## How it works

1. **Ingestion** (`loader-c*.py`): a producer thread reads `app.log` into a queue; a
   consumer thread takes *N* lines at a time, computes the SHA-256 hash of the
   concatenated lines (`web3_utils.new_transaction`), and calls `Logger.set(hash)`.
   It waits for each transaction receipt before sending the next one.
2. **On-chain storage** (`Logger.sol`): the contract stores `keccak256(hash) → true`.
3. **Verification** (`verifer.py`, `next-verifier.py`): the log file is split into
   chunks of the same size *N*; for each chunk the hash is recomputed and `Logger.get(hash)`
   is called. Any chunk whose hash is not found is reported as modified.

## Versions

The code used for each experiment is tagged:

| Tag | Experiment |
|---|---|
| `v1.0.1`, `v1.0.5`, `v.1.0.10`, `v1.0.20` | 10,000-line dataset, hashed chunks with N = 1, 5, 10, 20 |
| `v1.0.r1` | 10,000-line dataset, raw lines stored on-chain |
| `v2.0.1_5_10_20_14m` | 13,870,557-line dataset, N = 1, 5, 10, 20 (results in `results/14m_rows/`) |

Check out a tag with `git checkout <tag>` to get the exact code of that run.

## Requirements

- Python 3.10+
- Geth **v1.13.x** (the experiments used v1.13.14). Geth v1.14.0 removed Clique sealing.
- Node.js 18+ (only for the `hardhat/` alternative)

```bash
pip install web3==6.15.1 py-solc-x faker watchdog
```

`requirements.txt` lists the full environment that was used. It includes `pywin32`,
which installs only on Windows; remove that line on Linux or macOS.

## Running the experiments

### 1. Start the PoA network

```bash
geth --datadir ethereum-data init geth/genesis.json
geth --datadir ethereum-data --networkid 2041 --syncmode full \
     --http --http.addr 127.0.0.1 --http.port 8545 \
     --http.api eth,net,web3,personal,miner,admin,txpool,clique \
     --nodiscover --allow-insecure-unlock
```

In the Geth console, unlock the signer account and start sealing
(`miner.setEtherbase(eth.accounts[0])`, `miner.start()`). To add signers, connect the
nodes with `admin.addPeer(...)` and vote them in with `clique.propose("<address>", true)`.
See `geth/Installation.txt`. **Do not commit account key files or passwords.**

Set `GETH_DATA_PATH` in `constants.py` to the Geth data directory, so that the loaders
can measure storage growth.

### 2. Deploy the contract

```bash
python3 deploy.py          # writes build/abi.txt and build/address.txt
```

### 3. Prepare a log file

Use a dataset from [Loghub](https://github.com/logpai/loghub), or generate one:

```bash
python3 fake-logger.py     # writes fake.log (5 lines per second; Ctrl+C to stop)
mv fake.log app.log
```

To generate a large file quickly, remove `time.sleep(1)` in `fake-logger.py`.
[Fake-Apache-Log-Generator](https://github.com/kiritbasu/Fake-Apache-Log-Generator)
was also used for the large dataset.

### 4. Ingest

```bash
mkdir -p reports
python3 loader-c10.py      # N = 10; use loader-c1/c5/c20.py for other chunk sizes
```

The loader writes the Geth data-directory size before and after the run to
`reports/c_<N>.txt` and prints progress (every 10,000 lines in most loaders).

### 5. Verify

Set `N` at the top of `next-verifier.py` (or `verifer.py`) to the chunk size used for
ingestion, then run:

```bash
python3 next-verifier.py
```

To test tamper detection, modify a few lines in a copy of the log, set its path in
`next-verifier-m.py`, and run it; the modified chunks are reported as not verified.

## Results

All outputs are kept exactly as produced.

| Folder | Content |
|---|---|
| `results/10k_rows/case1` … `case4` | 10,000-line dataset, hashed chunks with N = 1, 10, 20, 5 (storage, ingestion log, verification of the original and of a modified copy) |
| `results/10k_rows/case5` | 10,000-line dataset, raw lines stored on-chain (N = 1) |
| `results/14m_rows/case_c1`, `case_c5`, `case_c10`, `case_c20` | 13,870,557-line dataset, N = 1, 5, 10, 20: ingestion logs (`next-import-*`), verification of the original (`next-result-*`) and of a modified copy (`*-m*`), and a `summary.txt` per run |
| `results/14m_rows/summary.txt`, `results/10k_rows/summary.txt` | Overview of all runs |

**Measurement notes**

- Storage = growth of the Geth data directory during a run.
- Ingestion time = first and last timestamp of the run; verification time = first and
  last timestamp in the verification output.
- The four large-dataset runs were executed one after another on the same chain
  (N = 20, 10, 5, then 1).
- With a Clique block period of 0, each transaction was sealed in its own block.

Two unit-conversion errors in the summary files are documented, with the corrected
values used in the paper, in [`results/CORRECTIONS.md`](results/CORRECTIONS.md).

| Chunk size N | On-chain storage | Ingestion time | Verification time |
|---|---|---|---|
| 1 | 14,062 MB | 172.6 h | 1,020 min |
| 5 | 2,664 MB | 15.8 h | 201 min |
| 10 | 1,207 MB | 7.3 h | 102 min |
| 20 | 942 MB | 7.3 h | 49 min |

## Known limitations of this prototype

- Ingestion processes complete log files; following a growing file (`tail.py`,
  `file-watch.py`) is a prototype and was not used in the experiments.
- Verification checks only that each chunk hash *exists* on-chain. It detects modified
  lines, but not deleted, reordered or duplicated chunks.
- If the number of lines is not a multiple of N, the last partial chunk is not recorded
  by `loader-c10.py` (blocking queue read), so verification reports it as not verified.
- The contract has no access control: any account can call `set`.

## Citation

```bibtex
@misc{islam2025logstamping,
  title         = {LogStamping: A Blockchain-Based Log Auditing Approach for Large-Scale Systems},
  author        = {Islam, Md Shariful and Rahman, M. Sohel},
  year          = {2025},
  eprint        = {2505.17236},
  archivePrefix = {arXiv}
}
```

## License

See [LICENSE](LICENSE).
