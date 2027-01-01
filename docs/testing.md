# Testing

Use [CI](ci.md) to match local verification to the affected
[Buildboard job](ci.md#jobs). The
[script map](../package.json) separates checks, integration and site
verification. A push does not deploy;
[deployment](deployment.md) is a separate step.
