# Side Badger

Astro and TypeScript marketing site for the Side Badger bill-splitting app. The application runs separately at `app.sidebadger.me`.

```bash
npm run dev          # start the Docker development site on localhost:4321
npm run docker:stop
npm run docker:logs
```

A push to `main` triggers TeamCity verification and a gated production deployment. The nightly verifies without deploying. See [CI operations](docs/ci.md) for status, credentials and rollback, [project guidance](docs/project-guide.md) for white-label setup and policy pages, and [site structure](docs/site-structure.md) for the code layout.
