#!/usr/bin/env node
/* Prints the calculator config and the results for a list of scenarios as JSON.
 * Used by tools/build_seo_pages.py so that every number on the provider, versus
 * and sector pages comes from the same code as the calculator.
 * Usage: node tools/export_data.js '[{"kanaal":"winkel", ...answers}, ...]'
 */
"use strict";
global.window = {};
require("../assets/quiz-config.js");
const cfg = global.window.QUIZ_CONFIG;
const { compute } = require("../assets/quiz.js");

const scenarios = JSON.parse(process.argv[2] || "[]");
const results = scenarios.map((answers) => {
  const full = compute(answers, cfg).channels[0];
  const rows = full.rows.map((r) => ({ id: r.provider.id, name: r.provider.name, plan: r.plan.label, planId: r.plan.id, monthly: r.monthly, fits: r.fits, oneOff: r.oneOff }));
  /* cost of every single plan, also the ones that are not the cheapest */
  const plans = {};
  cfg.providers.forEach((p) => (p.plans || []).filter((pl) => (pl.channel || "winkel") === full.id).forEach((pl) => {
    const one = Object.assign({}, cfg, { providers: [Object.assign({}, p, { plans: [pl], onRequest: null })] });
    const row = compute(answers, one).channels[0].rows[0];
    (plans[p.id] = plans[p.id] || []).push({ planId: pl.id, plan: pl.label, monthly: row.monthly, fits: row.fits });
  }));
  return { channel: full.id, input: full.input, rows: rows, plans: plans };
});
process.stdout.write(JSON.stringify({ checkedOn: cfg.checkedOn, providers: cfg.providers, results: results }));
