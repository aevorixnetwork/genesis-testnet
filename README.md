# Aevorix Network | Genesis Testnet

Verify network settings, compare recent blocks and find public full-node instructions. This repository covers the testnet only. Test assets have no cash value.

| Setting | Value |
|---|---|
| EVM chain ID | 731914 (0xb2b0a) |
| Network ID | 731914 |
| Consensus network | aevorix-preview-1 |
| Currency | AVRX · 18 decimals |
| HTTPS JSON-RPC | https://testnet.aevorix.network/ |
| Explorer | [AevorixScan](https://explorer.aevorix.network/) |
| Faucet | [Testnet faucet](https://testnet.aevorix.network/#faucet) |

## Check the public endpoint

Review [verify.py](verify.py), then run it with Python 3 from this directory.

```sh
python3 verify.py
```

The script reads the [peer release manifest](https://aevorix.network/node-tools/peer-release.json) and calls eth_chainId, net_version and eth_getBlockByNumber. It checks the network identifiers and compares a recent block's parent reference with the preceding block's hash. No wallet, API key or transaction is required.

Run it again after several blocks to compare heights. A matching pair of responses from one endpoint cannot establish independent consensus, security or uptime. The printed genesis checksum is the published value for the genesis file. Verify the downloaded file separately.

## Cross-check with a node

Follow the [full node guide](https://aevorix.network/nodes) and verify release checksums before installation. On a synced node, compare the same height and block hash with the public endpoint. If they disagree, record the height, both hashes and client versions before investigating. Keep signing keys private.

[RPC documentation](https://aevorix.network/rpc) · [Validator onboarding](https://aevorix.network/validators) · [Network status](https://aevorix.network/status) · [Security disclosure](https://aevorix.network/disclosure)
