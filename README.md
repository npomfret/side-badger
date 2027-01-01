# Side Badger

Astro and TypeScript marketing site for the Side Badger bill-splitting app. The application runs separately at `app.sidebadger.me`.

```bash
npm run dev          # start the Docker development site on localhost:4321
npm run docker:stop
npm run docker:logs
```

Buildboard verifies each push to `main` and every night. It does not deploy: a release is run by hand. See [CI operations](docs/ci.md) for build status, [deployment](docs/deployment.md) for releases, credentials and rollback, [project guidance](docs/project-guide.md) for white-label setup and policy pages, and [site structure](docs/site-structure.md) for the code layout.
