// SPDX-License-Identifier: MIT
pragma solidity ^0.8.18;

contract GenomicDataAccess {

    enum Role { None, Admin, Patient, Researcher }

    struct Consent {
        bool isGiven;
        uint256 timestamp;
    }

    struct PredictionLog {
        address researcher;
        string modelVersion;
        string dataHash;
        string predictionHash;
        uint256 timestamp;
    }

    address public owner;

    mapping(address => Role) public roles;
    mapping(address => mapping(address => Consent)) public consents; // patient => researcher => consent
    PredictionLog[] public predictions;

    event RoleAssigned(address user, Role role);
    event ConsentGiven(address indexed patient, address indexed researcher);
    event ConsentRevoked(address indexed patient, address indexed researcher);
    event PredictionLogged(address indexed researcher, string modelVersion, string dataHash, string predictionHash);

    modifier onlyOwner() {
        require(msg.sender == owner, "Not contract owner");
        _;
    }

    modifier onlyRole(Role r) {
        require(roles[msg.sender] == r, "Not authorized");
        _;
    }

    constructor() {
        owner = msg.sender;
        roles[msg.sender] = Role.Admin;
    }

    function assignRole(address user, Role role) external onlyOwner {
        roles[user] = role;
        emit RoleAssigned(user, role);
    }

    function giveConsent(address researcher) external onlyRole(Role.Patient) {
        consents[msg.sender][researcher] = Consent(true, block.timestamp);
        emit ConsentGiven(msg.sender, researcher);
    }

    function revokeConsent(address researcher) external onlyRole(Role.Patient) {
        consents[msg.sender][researcher] = Consent(false, block.timestamp);
        emit ConsentRevoked(msg.sender, researcher);
    }

    function hasConsent(address patient, address researcher) public view returns (bool) {
        return consents[patient][researcher].isGiven;
    }

    function logPrediction(string memory modelVersion, string memory dataHash, string memory predictionHash, address patient) 
        external onlyRole(Role.Researcher) {
        
        require(hasConsent(patient, msg.sender), "No consent from patient");

        predictions.push(PredictionLog({
            researcher: msg.sender,
            modelVersion: modelVersion,
            dataHash: dataHash,
            predictionHash: predictionHash,
            timestamp: block.timestamp
        }));

        emit PredictionLogged(msg.sender, modelVersion, dataHash, predictionHash);
    }

    function getPredictionCount() external view returns (uint256) {
        return predictions.length;
    }
}
