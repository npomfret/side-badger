// CI on the estate Jenkins. The shared `snowmonkey` library (operations repository
// npomfret/snowmonkey-proxy-common, jenkins-pilot/library/) owns how legs run:
// one exact revision, an empty workspace per leg, branch polling and a 22:00
// Europe/London nightly whether or not anything changed.
//
// A green build proves the existing strict checks, the unit and output suites
// and all three browser shards passed. Docker and actual-image nginx acceptance
// run on prod during deployment; these legs do not run the image checks or
// test live services. No credentials enter test legs. Deploy is not part of
// verification.
@Library('snowmonkey') _

// The agent reads no shell profile, so nvm is not loaded: Node comes from the
// agent's tool path. This asserts it is the version .node-version names, as
// TeamCity's nvm step selected, failing in seconds and naming what is missing.
def toolchain = [name: 'toolchain', command: '''
command -v node >/dev/null 2>&1 || { echo "this agent has no node on PATH" >&2; exit 1; }
wanted="$(tr -d '[:space:]' < .node-version)"
[ "$(node -v)" = "v$wanted" ] || { echo ".node-version wants Node $wanted; this agent has $(node -v)" >&2; exit 1; }
echo "node $(node -v), npm $(npm -v)"
''']
// `npm ci`: exactly the lockfile, and fails if it disagrees with package.json.
def install = [name: 'install', command: 'npm ci']
// Strict i18n, CI behaviour (no `test.only`), and npm's debug log kept with the
// leg's archived evidence instead of in ~/.npm/_logs.
def legEnvironment = ['I18N_MODE=strict', 'CI=true', 'npm_config_logs_dir={logs}/npm']

// Owner requires one build or test at a time on the shared Mac, including the
// compile and check legs, so every leg takes the estate-wide high_cpu lock.
// Gates previously fit 10 minutes on GitHub; they keep TeamCity's 15. Closures,
// not methods: a Jenkinsfile method cannot see the script's variables. No
// parameter defaults: Jenkins' CPS ignores them on closures.
def leg = { String name, String command, Map reporting ->
    [name: name, timeoutMinutes: 15, environment: legEnvironment, locks: ['high_cpu'],
            steps: [toolchain, install, [name: name.toLowerCase(), command: command]]] + reporting
}

// One browser shard. Playwright serves a preview build on E2E_PORT; Jenkins
// uses its own port so a shard cannot meet one of TeamCity's (18520) while both
// systems run this project. Its idempotent install fetches only the Chromium
// the locked Playwright pins into the agent's per-user cache. Serial shards took
// 19, 12 and 14 minutes on GitHub; they keep their 30-minute budget.
def browserShard = { int shard ->
    [name: "Browser Tests (${shard})".toString(), timeoutMinutes: 30, environment: legEnvironment + ['E2E_PORT=18620'],
            locks: ['high_cpu'], junit: 'test-results/playwright.xml', artifacts: ['test-results/*.xml'],
            zips: [[name: 'browser-evidence.zip', paths: ['test-results/playwright']]],
            steps: [toolchain, install,
                    [name: 'chromium', command: 'npx --no-install playwright install chromium'],
                    [name: 'browser tests', command: "npm run test:e2e -- --shard=${shard}/3".toString()]]]
}

snowmonkeyPipeline(legs: [
    leg('Compile', 'npm run compile', [:]),
    leg('Static Checks', 'npm run verify:checks', [:]),
    leg('Unit Tests', 'npm test -- --run', [junit: 'test-results/unit.xml', artifacts: ['test-results/*.xml']]),
    leg('Integration Tests', 'npm run verify:integration', [junit: 'test-results/site.xml', artifacts: ['test-results/*.xml']]),
    browserShard(1),
    browserShard(2),
    browserShard(3),
],
// Ships one revision a green Verify passed to production over SSH; deploy.sh
// requires the production key in the job's ssh-agent and the checkout at that
// exact revision. Run by hand while TeamCity still deploys every push. The
// commit that pauses TeamCity sets `after: 'push'`, so each green Verify a push
// started deploys, as TeamCity's Deploy (Production) did.
deploy: [timeoutMinutes: 45, after: 'manual', sshKey: 'side-badger-production',
         artifacts: ['tmp/logs/deploy-*.log'],
         steps: [[name: 'deploy', command: 'bash scripts/deploy.sh --config deploy/production.conf --revision "$SOURCE_REVISION"']]])
