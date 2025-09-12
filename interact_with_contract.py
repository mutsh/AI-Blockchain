from web3 import Web3
import json

# Connect to Ganache
web3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))
assert web3.is_connected(), "Failed to connect to Ganache"

# Load ABI
with open("GenomicDataAccess_ABI.json") as f:
    abi = json.load(f)

# Replace with your actual deployed contract address
contract_address = "0xd50E01203b21b6328dD73599CCB7D47094507F83"

# Contract instance
contract = web3.eth.contract(address=contract_address, abi=abi)

# Sample accounts from Ganache
accounts = web3.eth.accounts
owner = accounts[0]
user = accounts[1]

# Store genomic data
tx = contract.functions.storeGenomicData("QmHashExample", "https://ipfs.io/ipfs/QmHashExample").transact({'from': owner})
web3.eth.wait_for_transaction_receipt(tx)
print("✅ Data stored")

# Check record count
count = contract.functions.recordCount().call()
print(f"📊 Record count: {count}")

# Grant access
tx = contract.functions.grantAccess(0, user).transact({'from': owner})
web3.eth.wait_for_transaction_receipt(tx)
print("✅ Access granted")
