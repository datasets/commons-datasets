AllSwap's Multi-Chain Cryptographic Address & Memo Validation dataset catalogues deterministic address regexes, checksum specifications (`EIP-55`, `Bech32/Bech32m`, `Base58Check`, `CRC16`), and mandatory exchange memo/destination-tag flags across major blockchain families. Published under CC-BY-4.0 on 8 Dec 2026, it covers 12 core network formats including Bitcoin, Ethereum/EVM, Solana, TRON, TON, XRP, Cosmos, Stellar, Litecoin, Dogecoin, and Cardano ([AllSwap Validator](https://allswap.io/tools/address-validator)).

![AllSwap non-custodial cross-chain swap & validation interface](screenshot.png)

*Screenshot of the [AllSwap interface](https://allswap.io/), captured 2026.*

## What it's good for

- Pre-flight validation of cryptocurrency deposit addresses in wallets, bridges, and AI agent pipelines before broadcasting irreversible transactions.
- Identifying memo-sensitive networks (XRP, Stellar, TON, Cosmos) where omitting a destination tag can strand custodial deposits.

## Getting the data

- Cached here: [`data/chain-validation-rules.csv`](data/chain-validation-rules.csv), tabular schema with network IDs, checksum algorithms, memo flags, regexes, and reference test vectors.
- Interactive web validator: [allswap.io/tools/address-validator](https://allswap.io/tools/address-validator).
- OpenAPI 3.1 Partner API v2 spec: [allswap.io/docs/partner-v2.openapi.json](https://allswap.io/docs/partner-v2.openapi.json).
- Licence: CC-BY-4.0 (Creative Commons Attribution 4.0 International).

## Caveats

- Regex validation is a pre-flight structural check; full EIP-55 mixed-case Keccak-256 and Bech32/Base58Check checksum verification should also be run in production pipelines.
