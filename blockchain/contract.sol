// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract StreetLightLog {
    string public status;

    struct LogEntry {
        string poleId;
        string status;
        uint256 timestamp;
        string repairLog;
    }

    LogEntry[] private entries;

    event StatusUpdated(
        string poleId,
        string status,
        uint256 timestamp,
        string repairLog
    );

    function updateStatus(
        string memory poleId,
        string memory _status,
        string memory repairLog
    ) public {
        status = _status;
        entries.push(LogEntry(poleId, _status, block.timestamp, repairLog));
        emit StatusUpdated(poleId, _status, block.timestamp, repairLog);
    }

    function getLogCount() public view returns (uint256) {
        return entries.length;
    }

    function getLog(uint256 index)
        public
        view
        returns (string memory, string memory, uint256, string memory)
    {
        LogEntry storage entry = entries[index];
        return (entry.poleId, entry.status, entry.timestamp, entry.repairLog);
    }
}