/**
 * Lightweight InvenTree REST API helper used by Playwright tests
 * for setup/teardown (creating test data, cleaning up after tests).
 */

import { APIRequestContext, request as playwrightRequest } from '@playwright/test';

export interface PartPayload {
  name: string;
  description?: string;
  category?: number | null;
  IPN?: string;
  is_template?: boolean;
  assembly?: boolean;
  component?: boolean;
  trackable?: boolean;
  purchaseable?: boolean;
  salable?: boolean;
  virtual?: boolean;
  active?: boolean;
  revision?: string;
  units?: string;
  variant_of?: number | null;
}

export class InvenTreeAPI {
  private baseUrl: string;
  private token: string;

  constructor(baseUrl: string, token: string) {
    this.baseUrl = baseUrl.replace(/\/$/, '');
    this.token = token;
  }

  static async create(
    baseUrl = process.env.INVENTREE_BASE_URL ?? 'http://localhost',
    username = process.env.INVENTREE_USERNAME ?? 'admin',
    password = process.env.INVENTREE_PASSWORD ?? 'password123',
  ): Promise<InvenTreeAPI> {
    const ctx = await playwrightRequest.newContext({ baseURL: baseUrl });
    const resp = await ctx.get('/api/user/token/', {
      headers: {
        'Authorization': 'Basic ' + Buffer.from(`${username}:${password}`).toString('base64'),
      },
    });
    if (!resp.ok()) throw new Error(`Auth failed: ${resp.status()}`);
    const { token } = await resp.json();
    await ctx.dispose();
    return new InvenTreeAPI(baseUrl, token);
  }

  private headers() {
    return { Authorization: `Token ${this.token}`, 'Content-Type': 'application/json' };
  }

  async createPart(payload: PartPayload): Promise<{ pk: number; [k: string]: unknown }> {
    const resp = await fetch(`${this.baseUrl}/api/part/`, {
      method: 'POST',
      headers: this.headers(),
      body: JSON.stringify(payload),
    });
    if (!resp.ok) throw new Error(`Create part failed: ${resp.status} ${await resp.text()}`);
    return resp.json();
  }

  async deletePart(pk: number): Promise<void> {
    const resp = await fetch(`${this.baseUrl}/api/part/${pk}/`, {
      method: 'DELETE',
      headers: this.headers(),
    });
    if (resp.status !== 204 && resp.status !== 200) {
      console.warn(`Delete part ${pk} returned ${resp.status}`);
    }
  }

  async createCategory(name: string, parentId?: number): Promise<{ pk: number; [k: string]: unknown }> {
    const body: Record<string, unknown> = { name };
    if (parentId !== undefined) body.parent = parentId;
    const resp = await fetch(`${this.baseUrl}/api/part/category/`, {
      method: 'POST',
      headers: this.headers(),
      body: JSON.stringify(body),
    });
    if (!resp.ok) throw new Error(`Create category failed: ${resp.status}`);
    return resp.json();
  }

  async deleteCategory(pk: number): Promise<void> {
    await fetch(`${this.baseUrl}/api/part/category/${pk}/`, {
      method: 'DELETE',
      headers: this.headers(),
    });
  }

  async listParts(params: Record<string, string | number> = {}): Promise<unknown[]> {
    const qs = new URLSearchParams(Object.entries(params).map(([k, v]) => [k, String(v)]));
    const resp = await fetch(`${this.baseUrl}/api/part/?${qs}`, {
      headers: this.headers(),
    });
    if (!resp.ok) throw new Error(`List parts failed: ${resp.status}`);
    const data = await resp.json();
    return data.results ?? data;
  }
}
