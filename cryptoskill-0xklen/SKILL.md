---
name: cryptoskill-0xklen
description: "Two pre-claim verification checklists adapted from 0xklen: verify an NFT airdrop claim contract (frozen snapshot, committed Merkle root, single claim) and screen an airdrop recipient list for sybil clusters. Read-only checks only; use before Baba claims or joins an airdrop."
---

# Cryptoskill 0xklen — Pre-Claim Verification

Two checklists adapted from 0xklen (source: github.com/jiayaoqijia/cryptoskill, skills `0xklen-design-nft-airdrop-claim` and `0xklen-screen-airdrop-recipients-for-sybil-clusters`). They were written for project owners who design claims, so use them here from the other side: verify a project before Baba claims or joins it.

## Hard rules for this workspace

- Run read-only checks only, such as `cast call`, `cast logs`, and `grep` on public source.
- Never run a live claim, mint, or transfer with any private key, and never ask Baba for one.
- A real claim is done by Baba himself in his own browser, only after every check below passes.
- If any check fails or cannot be verified, report FAIL and stop.

## Checklist A: verify an NFT airdrop claim

Use this when an NFT airdrop or claim lets eligible addresses mint for free.

- Freeze check: confirm the snapshot is frozen before claims open by reading the committed root and the snapshot block.
  - `cast call $AIRDROP "merkleRoot()(bytes32)" --rpc-url $RPC`
  - `cast call $AIRDROP "snapshotBlock()(uint256)" --rpc-url $RPC`
  - Eligibility derived from `block.number` at claim time is gameable, so fail the project if the root or the block is not committed.
- Claim flag check: confirm the claim flag is set before the transfer (checks-effects-interactions).
  - `grep -nE 'claimed\[|_setClaimed|hasClaimed' src/Airdrop.sol`
- Deadline check: read the claim end and any post-deadline sweep.
  - `cast call $AIRDROP "claimEnd()(uint256)" --rpc-url $RPC`
  - A sweep to the owner is acceptable only if pre-announced, since an unannounced sweep rug-pulls unclaimed tokens.
- Amount check: confirm the token quantity per leaf is committed in the root, not fetched from a mutable API.
- Double-claim check: simulate a double claim and a forged proof with read-only calls only, never with a live send.
  - `cast call $AIRDROP "claim(bytes32[],uint256)" "$PROOF" 1 --from $ELIGIBLE --rpc-url $RPC`
  - `cast call $AIRDROP "claim(bytes32[],uint256)" "[0x00]" 1 --from $NOT_LISTED --rpc-url $RPC`
  - Pass means the first claim simulates fine, a second claim from the same address reverts, and a proof for an ineligible address reverts.
- Gas check: confirm the per-proof gas cost scales acceptably with tree depth for large allowlists.
- Report the root, the snapshot block, the window, and the double-claim result.

## Pitfalls in a claim design

- Setting the root after the announcement lets the owner add or remove addresses at will.
- A leaf that includes an amount served by an API rather than committed in the root lets the amount change.
- A claim window with no end lets a griefer hold tokens out of circulation forever.
- Reusing a Merkle tree across seasons lets last season's proof claim this season's allocation.
- Claiming transfers by index, so if the supply was not fully minted the last claimants revert.

## Checklist B: screen recipients for sybil clusters

Use this when reviewing an airdrop list or judging whether a project's distribution looks farmed.

- Export the recipient set with first-funding info. For each address find who first sent it gas and when.
  - `cast logs --from-block 0 --address $TOKEN "Transfer(address,address,uint256)" --rpc-url $RPC`
- Build a funding graph with edges from funder to recipient. A single funder whose out-degree exceeds 20 with small equal amounts is a faucet cluster.
- Cluster by funder, amount range, and day. Threshold: same funder plus same amount bucket plus same 24h window for 5 or more wallets is a cluster, so drop it.
- Check behavioural signals: identical tx ordering, same DEX router, identical swap sizes, funding within seconds. Score equals funding link plus timing link plus behaviour link, and 2 of 3 is sybil.
- Weight positive signals: distinct funding paths, varying amounts, timing spread over months, real gas spend, bridge usage. Reward these rather than raw activity counts.
- Publish the criteria and a self-report window such as 48h so false positives can appeal, and keep an exclusion log keyed by cluster id.
- Report cluster count, excluded wallets, and the rule triggered for each.

## Pitfalls in sybil screening

- A funding-link-only filter drops legitimate users who withdraw from the same exchange hot wallet in a batch.
- Counting raw transaction counts rewards bots, since a wallet with 1,000 dust txs is more farmed than one with 5 meaningful ones.
- Retroactive threshold leakage: if criteria are known before the snapshot, farmers optimise to them, so hold thresholds until after the snapshot.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
