// SPDX-License-Identifier: GPL-3.0
pragma solidity >=0.4.16 <0.9.0;
contract Logger {
    mapping(bytes32 => string) entryMap;

    function set(string memory keyStr, string memory text) public {
        bytes32 key = keccak256(abi.encodePacked(keyStr));
        entryMap[key] = text;
    }

    function get(string memory text) public view returns (string memory) {
        bytes32 key = keccak256(abi.encodePacked(text));
        return entryMap[key];
    }
}
