"""Read public Aevorix Testnet metadata. Python 3, standard library only."""
import json
import urllib.request

def read(url, payload=None):
    data = json.dumps(payload).encode() if payload else None
    req = urllib.request.Request(url, data=data, headers={"User-Agent": "Aevorix-Testnet-Check/1.0", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as response:
        return json.load(response)

def rpc(method, *params):
    reply = read("https://testnet.aevorix.network/", {
        "jsonrpc": "2.0", "id": 1, "method": method, "params": params
    })
    if "error" in reply or reply.get("id") != 1:
        raise RuntimeError("RPC error calling " + method)
    return reply["result"]

def main():
    release = read("https://aevorix.network/node-tools/peer-release.json")
    chain = int(rpc("eth_chainId"), 16)
    network = int(rpc("net_version"))
    if (chain, network, release["evmChainId"], release["chain"]) != (731914, 731914, 731914, "aevorix-preview-1"):
        raise ValueError("Check the RPC and release manifest identities")
    latest = rpc("eth_getBlockByNumber", "latest", False)
    height = int(latest["number"], 16)
    parent = rpc("eth_getBlockByNumber", hex(height - 1), False)
    if int(parent["number"], 16) != height - 1 or latest["parentHash"] != parent["hash"]:
        raise ValueError("Adjacent block references disagree")
    print("EVM chain ID:", chain, "Network ID:", network)
    print("Consensus network:", release["chain"])
    print("Published genesis file SHA-256:", release["genesis"])
    print("Block:", height, latest["hash"])
    print("Parent:", height - 1, parent["hash"])

if __name__ == "__main__":
    main()
