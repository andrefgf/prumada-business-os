// The runner contract. Implement these three interfaces and the orchestration
// loop (see README) writes results.csv via ../record.mjs. Nothing here mocks a
// wallet — a Wallet implementation drives a real extension.

import type { Page } from '@playwright/test'

/** Result values must match matrix/flows.md and record.mjs's VALID set. */
export type Result = 'pass' | 'fail' | 'blocked' | 'pending' | 'n/a'

export interface FlowOutcome {
  result: Result
  /** REQUIRED when result === 'fail'. Path to the recorded video/trace. */
  evidence_url?: string
  notes?: string
}

/**
 * Drives one real wallet extension. This is the seam to defi-wallet-e2e:
 * the bodies below are exactly its metamask-actions.ts logic, generalised
 * across wallets. `rdns` is the ground-truth identity used everywhere else.
 */
export interface Wallet {
  readonly name: string          // display name as announced via EIP-6963
  readonly rdns: string          // e.g. 'io.metamask' — the trustworthy id
  /** Approve the pending connect/sign popup. */
  approve(): Promise<void>
  /** Reject/decline the pending popup the way a user would (flow 4). */
  reject(): Promise<void>
  /** The account the wallet actually has selected — read from the wallet, not the dApp. */
  selectedAccount(): Promise<string>
}

/**
 * Per-dApp selectors and triggers. One small implementation per dApp; the
 * Aave one is the reference because defi-wallet-e2e already drives it.
 */
export interface DappAdapter {
  readonly name: string
  readonly url: string
  /** Open the connect modal and pick the wallet by its EIP-6963 name. */
  openConnectAndPick(page: Page, wallet: Wallet): Promise<void>
  /** The address the dApp shows as connected (DOM/app state — compared against ground truth). */
  connectedAddress(page: Page): Promise<string | null>
  /** Trigger a personal_sign / SIWE. Returns the message the dApp asked to sign. */
  triggerSign(page: Page): Promise<{ message: string }>
  /** The signature the dApp received back, if it exposes it; else read from the request. */
  lastSignature(page: Page): Promise<string | null>
}

/** A flow takes the page, the wallet, and the adapter, and returns a verdict. */
export type Flow = (page: Page, wallet: Wallet, dapp: DappAdapter) => Promise<FlowOutcome>
