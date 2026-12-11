---
name: Solidity
slug: solidity
rank: 59
description: Contract-oriented language for writing Ethereum smart contracts, the primary language of decentralised finance.
logo: https://upload.wikimedia.org/wikipedia/commons/9/98/Solidity_logo.svg
website: https://soliditylang.org
github: ethereum/solidity
year: 2014
paradigm: [oop, imperative]
typing: static
compilation: compiled
tags: [blockchain, ethereum, smart-contracts, defi, web3]
---

Solidity compiles to EVM bytecode that runs on the Ethereum network and every EVM-compatible chain. Its syntax draws from JavaScript and C++, and it includes concepts specific to blockchain like `payable` functions, `msg.sender`, and `require` guards for access control. Security auditing is critical, bugs in deployed contracts are often irreversible.

Smart contracts hold real money, so security is the main concern, with problems like reentrancy and integer handling needing careful attention. Tools such as Foundry and Hardhat are used for testing, and audits are standard practice. Learn about gas costs and immutability before deploying anything valuable.
