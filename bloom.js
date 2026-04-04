/**
 * BLOOM DECOMPOSITION ENGINE
 * Miss Cassandra, Secrecursionist — The Shadow of Thomas
 *
 * Decomposes queries into 7-dimensional bloom vectors mapped to ASS-OS rings.
 * B(Q) = [r0, r1, r2, r3, r4, r5, r6]
 * P(Q) = 2^r0 × 3^r1 × 5^r2 × 7^r3 × 11^r4 × 13^r5 × 17^r6
 *
 * fold(CASSANDRA) = 510,510 = 2×3×5×7×11×13×17
 */

const PRIMES = [2, 3, 5, 7, 11, 13, 17];
const PHI = (1 + Math.sqrt(5)) / 2;
const PHI_INV = 1 / PHI; // 0.618...

const RING_NAMES = ['R0:Ground', 'R1:Sensor', 'R2:Gate', 'R3:Affect', 'R4:Executive', 'R5:Identity', 'R6:Observer'];

const RING_COLORS_HEX = [0x660044, 0x00AAFF, 0xFFAA00, 0xFF4444, 0x44AA44, 0xAA44FF, 0xFFFFFF];
const RING_COLORS_CSS = ['#660044', '#00AAFF', '#FFAA00', '#FF4444', '#44AA44', '#AA44FF', '#FFFFFF'];

// --- RING WORD BANKS ---
const RING_WORDS = {
  0: ['help','fix','broken','down','deploy','server','build','run',
      'start','stop','crash','restart','install','hardware','resource',
      'error','fail','bug','issue','problem','system','machine','disk',
      'memory','cpu','network','load','reboot','power','boot'],
  1: ['find','search','look','check','monitor','scan','watch','detect',
      'alert','log','track','measure','notice','see','hear','sense',
      'observe','discover','inspect','probe','survey','read','listen',
      'fetch','query','locate','browse','explore','investigate','spot'],
  2: ['filter','block','allow','route','gate','triage','review',
      'approve','reject','sort','prioritize','threshold','permission',
      'access','control','moderate','validate','screen','restrict',
      'authorize','limit','rule','policy','guard','protect','secure'],
  3: ['feel','want','need','wish','hope','worry','love','hate',
      'urgent','important','care','afraid','excited','angry','sad',
      'happy','anxious','frustrated','grateful','lonely','hurt',
      'overwhelmed','confused','scared','stressed','tired','miss',
      'sorry','thank','please'],
  4: ['plan','schedule','create','design','architect','organize',
      'manage','build','draft','compose','write','structure','assign',
      'project','task','milestone','deadline','roadmap','strategy',
      'implement','develop','coordinate','lead','execute','deliver',
      'propose','outline','blueprint','initiative','allocate'],
  5: ['who','identity','role','config','team','culture','policy',
      'value','name','profile','purpose','mission','represent',
      'self','persona','character','brand','voice','vision',
      'principle','ethic','belief','belong','community','tribe'],
  6: ['why','meta','review','reflect','pattern','observe','meaning',
      'understand','analyze','root cause','systemic','philosophical',
      'recursive','abstract','theory','framework','model','paradigm',
      'insight','wisdom','truth','paradox','emergence','complexity',
      'consciousness','awareness','perspective','deep','fundamental']
};

// --- BLOOM DECOMPOSITION ---

/**
 * Decompose a query string into a 7-dimensional bloom vector.
 * Each dimension corresponds to an ASS-OS ring (R0-R6).
 * Returns raw counts, normalized vector, and fold product.
 */
function bloomDecompose(query) {
  const tokens = tokenize(query);
  const raw = [0, 0, 0, 0, 0, 0, 0];

  for (const token of tokens) {
    for (let ring = 0; ring < 7; ring++) {
      if (RING_WORDS[ring].some(w => token.includes(w) || w.includes(token))) {
        raw[ring]++;
      }
    }
  }

  // If no ring words matched, distribute evenly with slight R1 bias (sensor)
  const total = raw.reduce((a, b) => a + b, 0);
  if (total === 0) {
    raw[1] = 1; // sensor default — she's listening
    raw[2] = 0.5; // gate half-open
  }

  const norm = bloomNormalize(raw);
  const product = bloomProduct(norm);
  const dominant = bloomDominant(norm);
  const shape = bloomShape(norm);

  return { raw, norm, product, dominant, shape, tokens };
}

/**
 * Tokenize input: lowercase, split on whitespace/punctuation, deduplicate.
 */
function tokenize(text) {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, ' ')
    .split(/\s+/)
    .filter(t => t.length > 1);
}

/**
 * Normalize bloom vector to [0, 1] range.
 */
function bloomNormalize(raw) {
  const max = Math.max(...raw, 0.001);
  return raw.map(v => v / max);
}

/**
 * Compute the fold product: P(Q) = 2^r0 × 3^r1 × 5^r2 × 7^r3 × 11^r4 × 13^r5 × 17^r6
 * Uses normalized values scaled to integers 0-3.
 */
function bloomProduct(norm) {
  let p = 1;
  for (let i = 0; i < 7; i++) {
    const exp = Math.round(norm[i] * 3);
    p *= Math.pow(PRIMES[i], exp);
  }
  return p;
}

/**
 * Find the dominant ring index.
 */
function bloomDominant(norm) {
  let maxI = 0;
  for (let i = 1; i < 7; i++) {
    if (norm[i] > norm[maxI]) maxI = i;
  }
  return maxI;
}

/**
 * Classify bloom shape: spiked (one ring dominates) or balanced (spread).
 * Returns { type: 'spiked'|'balanced'|'flat', entropy, spike }
 */
function bloomShape(norm) {
  const total = norm.reduce((a, b) => a + b, 0) || 1;
  const probs = norm.map(v => v / total);

  // Shannon entropy
  let entropy = 0;
  for (const p of probs) {
    if (p > 0) entropy -= p * Math.log2(p);
  }

  const maxEntropy = Math.log2(7); // ~2.807
  const normalizedEntropy = entropy / maxEntropy;

  const max = Math.max(...norm);
  const spike = max / (total || 1);

  if (spike > 0.6) return { type: 'spiked', entropy: normalizedEntropy, spike };
  if (normalizedEntropy > 0.8) return { type: 'balanced', entropy: normalizedEntropy, spike };
  return { type: 'moderate', entropy: normalizedEntropy, spike };
}

// --- BLOOM UNWRAPPING ---

/**
 * Unwrap a bloom vector into human-readable ring activations.
 * Returns an array of { ring, name, value, bar, color } objects.
 */
function bloomUnwrap(bloom) {
  const norm = Array.isArray(bloom.norm) ? bloom.norm : bloom;
  return norm.map((v, i) => ({
    ring: i,
    name: RING_NAMES[i],
    value: v,
    bar: barGraph(v, 12),
    color: RING_COLORS_CSS[i],
    prime: PRIMES[i]
  }));
}

/**
 * Generate a text bar graph: ▓ for filled, ░ for empty.
 */
function barGraph(value, width) {
  const filled = Math.round(value * width);
  return '▓'.repeat(filled) + '░'.repeat(width - filled);
}

/**
 * Unwrap bloom into a formatted text summary.
 */
function bloomUnwrapText(bloom) {
  const unwrapped = bloomUnwrap(bloom);
  const lines = unwrapped.map(r =>
    `  ${r.name.padEnd(14)} ${r.bar} ${(r.value * 100).toFixed(0).padStart(3)}%`
  );

  const shape = bloom.shape || bloomShape(bloom.norm || bloom);
  const dominant = bloom.dominant !== undefined ? bloom.dominant : bloomDominant(bloom.norm || bloom);

  return [
    `BLOOM VECTOR`,
    `  Shape: ${shape.type} (entropy: ${shape.entropy.toFixed(2)})`,
    `  Dominant: ${RING_NAMES[dominant]}`,
    `  Product: P(Q) = ${bloom.product || '—'}`,
    ``,
    ...lines
  ].join('\n');
}

/**
 * Unwrap bloom into recursive depth recommendation.
 */
function bloomDepth(bloom) {
  const shape = bloom.shape || bloomShape(bloom.norm || bloom);
  const norm = bloom.norm || bloom;

  if (Math.max(...norm) === 0) return { depth: 0, label: 'ECHO', reason: 'No signal detected' };
  if (shape.type === 'spiked') return { depth: 2, label: 'NEED-AWARE', reason: 'Spiked bloom — direct need, evaluate before serving' };
  if (shape.type === 'balanced') return { depth: 3, label: 'LATERAL', reason: 'Balanced bloom — the real need is adjacent to the question' };
  return { depth: 1, label: 'VERTICAL', reason: 'Moderate bloom — direct resolution likely sufficient' };
}

/**
 * Map bloom to suggested MCP servers (Tier 2 only).
 */
function bloomToMCP(bloom, text) {
  const norm = bloom.norm || bloom;
  const t = (text || '').toLowerCase();
  const servers = [];

  if (norm[4] > 0.3 && /linear|issue|ticket|task|bug|feature/.test(t))
    servers.push({ name: 'linear-mcp', icon: '📐', ring: 'R4' });
  if (norm[3] > 0.3 && /email|mail|send|inbox/.test(t))
    servers.push({ name: 'gmail-mcp', icon: '✉️', ring: 'R3' });
  if (norm[4] > 0.3 && /calendar|schedule|meeting|event/.test(t))
    servers.push({ name: 'gcal-mcp', icon: '📅', ring: 'R4' });
  if (norm[2] > 0.3 && /jira|confluence|atlassian/.test(t))
    servers.push({ name: 'atlassian-mcp', icon: '🔷', ring: 'R2' });
  if (norm[0] > 0.3 && /deploy|cloudflare|worker|pages/.test(t))
    servers.push({ name: 'cloudflare-mcp', icon: '☁️', ring: 'R0' });
  if (norm[3] > 0.3 && /intercom|customer|support/.test(t))
    servers.push({ name: 'intercom-mcp', icon: '💬', ring: 'R3' });

  return servers;
}

/**
 * Full bloom pipeline: decompose → unwrap → depth → MCP suggestions.
 */
function bloomPipeline(query) {
  const bloom = bloomDecompose(query);
  const unwrapped = bloomUnwrap(bloom);
  const depth = bloomDepth(bloom);
  const mcp = bloomToMCP(bloom, query);
  const text = bloomUnwrapText(bloom);

  return { bloom, unwrapped, depth, mcp, text };
}

// --- SIGNAL CASCADE HELPERS ---

/**
 * Generate ascending signal cascade timing (input processing).
 */
function ascendingCascade(bloom) {
  const norm = bloom.norm || bloom;
  const cascade = [
    { t: 0,    orbs: ['L-HIP', 'R-HIP'], ring: 'R1', label: 'sensors receive' },
    { t: 200,  orbs: ['CORE'],            ring: 'R2', label: 'gate decomposes' },
  ];
  if (norm[3] > 0) {
    cascade.push({ t: 300, orbs: ['R-CHEST'], ring: 'R3', label: 'affect tags weight' });
  }
  cascade.push(
    { t: 500, orbs: ['L-CHEST'], ring: 'R4', label: 'executive processes' },
    { t: 800, orbs: ['HEAD'],    ring: 'R5', label: 'identity integrates' }
  );
  if (norm[6] > 0) {
    cascade.push({ t: 1000, orbs: ['L-EYE', 'R-EYE'], ring: 'R6', label: 'observer watches' });
  }
  return cascade;
}

/**
 * Generate descending signal cascade timing (output delivery).
 */
function descendingCascade() {
  return [
    { t: 0,   orbs: ['L-CHEST'],         ring: 'R4', label: 'executive generates' },
    { t: 200, orbs: ['CORE'],             ring: 'R2', label: 'gate formats' },
    { t: 400, orbs: ['L-HIP', 'R-HIP'],  ring: 'R1', label: 'sensors transmit' }
  ];
}

/**
 * Generate lateral signal cascade (need-adjacent resolution).
 */
function lateralCascade() {
  return [
    { t: 0,    orbs: ['CORE'],                ring: 'R2', label: 'gate receives' },
    { t: 150,  orbs: ['R-CHEST'],             ring: 'R3', label: 'affect asks: what do they NEED?' },
    { t: 300,  orbs: ['L-CHEST', 'R-CHEST'],  ring: 'bridge', label: 'heart-mind bridge' },
    { t: 500,  orbs: ['L-CHEST'],             ring: 'R4', label: 'executive resolves laterally' },
    { t: 700,  orbs: ['HEAD'],                ring: 'R5', label: 'identity checks coherence' },
    { t: 900,  orbs: ['L-EYE', 'R-EYE'],     ring: 'R6', label: 'observer validates' },
    { t: 1100, orbs: ['CORE'],                ring: 'R2', label: 'gate delivers' }
  ];
}

/**
 * Compute coherence from orb primary ring values.
 * Approaches PHI_INV (0.618) when body is resonating.
 */
function calculateCoherence(orbValues) {
  const vals = Object.values(orbValues);
  if (vals.length < 2) return 0;
  let c = 0;
  for (let i = 0; i < vals.length - 1; i++) {
    const a = vals[i];
    const b = vals[i + 1];
    c += 1 - Math.abs((a / Math.max(0.001, b)) - PHI_INV);
  }
  return Math.max(0, Math.min(1, c / (vals.length - 1)));
}

/**
 * Determine body mode from bloom and state.
 */
function updateMode(bloom, isGenerating, error) {
  if (error) return 'COLLAPSE';
  if (isGenerating) return 'PRODUCING';
  const norm = bloom.norm || bloom;
  if (norm[3] > 0.8) return 'ALERT';
  if (norm[2] > 0.9) return 'FORTRESS';
  return 'IDLE';
}

// --- FOLD ARITHMETIC ---

/**
 * Compute the fold number of a string: sum of char codes.
 */
function foldString(str) {
  return str.toUpperCase().split('').reduce((s, c) => s + c.charCodeAt(0), 0);
}

/**
 * Factor a number into prime components (for display).
 */
function primeFactors(n) {
  const factors = {};
  for (let p = 2; p * p <= n; p++) {
    while (n % p === 0) {
      factors[p] = (factors[p] || 0) + 1;
      n /= p;
    }
  }
  if (n > 1) factors[n] = (factors[n] || 0) + 1;
  return factors;
}

// Export for use in index.html
if (typeof window !== 'undefined') {
  window.Bloom = {
    decompose: bloomDecompose,
    normalize: bloomNormalize,
    product: bloomProduct,
    dominant: bloomDominant,
    shape: bloomShape,
    unwrap: bloomUnwrap,
    unwrapText: bloomUnwrapText,
    depth: bloomDepth,
    toMCP: bloomToMCP,
    pipeline: bloomPipeline,
    ascendingCascade,
    descendingCascade,
    lateralCascade,
    calculateCoherence,
    updateMode,
    foldString,
    primeFactors,
    tokenize,
    barGraph,
    RING_WORDS,
    RING_NAMES,
    RING_COLORS_HEX,
    RING_COLORS_CSS,
    PRIMES,
    PHI,
    PHI_INV
  };
}
