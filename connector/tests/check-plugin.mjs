#!/usr/bin/env node
// Offline check of the VibeLeads connector plugin. No network. Run: node tests/check-plugin.mjs
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const URL = 'https://www.vibeleads.app/mcp';
const CATEGORIES = ['Business & Operations', 'Communication', 'Creativity', 'Data & Analytics', 'Developer Tools', 'Education & Research', 'Entertainment', 'Finance', 'Healthcare', 'Other', 'Productivity', 'Scientific Research', 'Security', 'Travel'];
const failures = [];
let checks = 0;
const check = (ok, msg) => { checks += 1; if (!ok) failures.push(msg); };
const json = (rel) => { try { return JSON.parse(readFileSync(join(ROOT, rel), 'utf8')); } catch (e) { check(false, `${rel}: ${e.message}`); return {}; } };

const root = json('plugin.json');
const manifests = { root, codex: json('.codex-plugin/plugin.json'), claude: json('.claude-plugin/plugin.json'), cursor: json('.cursor-plugin/plugin.json') };
const market = json('.claude-plugin/marketplace.json');

// One server, the vibeleads.app address, in both server files.
// mcp.json follows the Agent Plugins schema (ChatGPT): "streamable-http".
// .mcp.json is the Claude Code file: "http".
const TRANSPORT = { 'mcp.json': 'streamable-http', '.mcp.json': 'http' };
for (const [rel, type] of Object.entries(TRANSPORT)) {
  const servers = json(rel).mcpServers || {};
  check(Object.keys(servers).length === 1, `${rel}: exactly one server`);
  check(servers.vibeleads?.url === URL && servers.vibeleads?.type === type, `${rel}: vibeleads must be ${type} ${URL}`);
}

// Names and versions agree.
check(/^\d+\.\d+\.\d+$/.test(root.version || ''), 'plugin.json: version must be semver');
for (const [k, m] of Object.entries(manifests)) {
  check(m.name === 'vibeleads', `${k}: name must be vibeleads`);
  check(m.version === root.version, `${k}: version differs from plugin.json`);
}
check(market.metadata?.version === root.version, 'marketplace version differs');

// Portable root manifest stays portable.
check(root.$schema === 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json', 'plugin.json: $schema');
for (const key of ['skills', 'mcpServers', 'apps', 'interface']) check(!(key in root), `plugin.json: no top-level ${key}`);
check(!existsSync(join(ROOT, '.app.json')), 'no .app.json');

// OpenAI listing fields.
const oa = root.extensions?.['com.openai'] || {};
const i = oa.interface || {};
check(i.displayName && i.displayName.length <= 30, 'displayName <= 30');
check(i.shortDescription && i.shortDescription.length <= 30, 'shortDescription <= 30');
check(i.longDescription && i.longDescription.length <= 4000, 'longDescription <= 4000');
check(CATEGORIES.includes(i.category), 'category must be an exact supported title');
check(Array.isArray(i.defaultPrompt) && i.defaultPrompt.length <= 3 && i.defaultPrompt.every((p) => p.length <= 128 && !p.includes('@')), 'defaultPrompt: up to 3, <= 128 chars, no @');
for (const k of ['websiteURL', 'supportURL', 'privacyPolicyURL', 'termsOfServiceURL']) check(/^https:\/\//.test(i[k] || ''), `${k} must be https`);
for (const k of ['logo', 'composerIcon']) check(i[k] && existsSync(join(ROOT, i[k])), `${k} file missing`);
// OpenAI MCP review: exactly 5 positive and 3 negative cases (developers.openai.com/plugins/deploy/submission).
const cases = oa.review?.test_cases || {};
const pos = Array.isArray(cases.positive) ? cases.positive : [];
const neg = Array.isArray(cases.negative) ? cases.negative : [];
check(pos.length === 5, 'review.test_cases.positive: exactly 5');
check(neg.length === 3, 'review.test_cases.negative: exactly 3');
check(pos.every((c) => c.description && c.prompt && c.tools_triggered && c.expected_behavior), 'positive cases: description, prompt, tools_triggered, expected_behavior');
check(neg.every((c) => c.description && c.prompt), 'negative cases: description, prompt');
check(!('prompts' in (oa.review || {})), 'review.prompts is not an OpenAI field');
check(!/charge|price|subscription|discount|promo/i.test(i.longDescription || ''), 'longDescription: no pricing or promotion wording');
check(typeof oa.publication?.release_notes === 'string' && oa.publication.release_notes.length > 0, 'release_notes present');
check(JSON.stringify(manifests.codex.interface) === JSON.stringify(i), '.codex-plugin interface must match plugin.json');

// Skills: frontmatter, no old Apify-hosted call shapes.
const skills = readdirSync(join(ROOT, 'skills'));
check(skills.length >= 1, 'at least one skill');
for (const s of skills) {
  const text = readFileSync(join(ROOT, 'skills', s, 'SKILL.md'), 'utf8');
  check(new RegExp(`^---\\nname: ${s}\\ndescription: .+\\n---\\n`).test(text), `${s}: frontmatter name/description`);
  for (const bad of ['mcp.apify.com', 'khadinakbar--vibeleads', 'call-actor']) check(!text.includes(bad), `${s}: mentions ${bad}`);
}

if (failures.length) { console.error(`FAIL: ${failures.length} of ${checks} checks\n- ` + failures.join('\n- ')); process.exit(1); }
console.log(`PASS: ${checks} checks, ${skills.length} skill(s)`);
