# Operations

## Day-1 And Day-2 Command Set

### Start / Create Infrastructure

```bash
edb-deployment <cloud> provision <project>
```

### Deploy Database Components

```bash
edb-deployment <cloud> deploy <project>
```

### Display Inventory And Access Details

```bash
edb-deployment <cloud> display <project>
edb-deployment <cloud> passwords <project>
edb-deployment <cloud> show <project>
```

### Open An SSH Session

```bash
edb-deployment <cloud> ssh <project> <host>
```

### Stop / Tear Down

```bash
edb-deployment <cloud> destroy <project>
edb-deployment <cloud> remove <project>
```

`destroy` removes provisioned resources. `remove` deletes the local workspace after resource checks pass.

## Project Workspace

The tool keeps state under:

```text
~/.edb-deployment/<cloud>/<project>/
```

Key files:

- `ansible_vars.json`
- `terraform_vars.json`
- `inventory.yml`
- `playbook.yml`
- `state.json`
- `.edbpass/`
- `ssh_config`

## Logs To Inspect

### Local Project Log

```text
~/.edb-deployment/log/<cloud>/<project>.log
```

### Service-Level Checks On Hosts

Use `ssh` to inspect services with `systemctl` and logs with `journalctl`.

Common services validated by the repository test suite:

- PostgreSQL: `postgresql-<version>`
- EPAS: `edb-as-<version>`
- PEM agent: `pemagent`
- PEM server web tier: `httpd`
- EFM: `edb-main-<efm-version>`
- Pgpool-II: `pgpool-II-<version>`
- HARP proxy: `harp-proxy`

## Backup And Data Safety Notes

Real backup-related logic is present in the architectures that include Barman.

- `EDB-RA-*` reference architectures deploy a Barman server
- `EDB-Always-On-*` architectures also include Barman checks and monitoring templates
- The functional tests explicitly run `barman check`

Operationally:

- inspect `display` and `passwords` output before teardown
- verify Barman health before destroying a long-lived environment
- remember that `destroy` is infrastructure-destructive for cloud-backed modes

## Health Validation Methods

### CLI-Level

```bash
edb-deployment <cloud> display <project>
edb-deployment <cloud> passwords <project>
edb-deployment <cloud> logs <project>
```

### Database-Level

Primary / standby validation used by the test suite:

```bash
psql -tA -d postgres -c "SELECT pg_is_in_recovery()"
```

Expected results:

- primary returns `f`
- standby returns `t`

### HA-Specific

EFM status:

```bash
/usr/edb/efm-<version>/bin/efm node-status-json main
```

Barman status:

```bash
barman check <server-name>
```

HARP leader status:

```bash
harpctl get leader <location> -o json
```

## Validation Checklist

1. Confirm `state.json` shows `PROVISIONED` after provisioning
2. Confirm `inventory.yml` exists and contains expected groups
3. Verify SSH connectivity to each node group
4. Validate database service status and listener ports
5. Validate PEM agent registration where applicable
6. Validate Barman / EFM / Pgpool-II / HARP according to the selected architecture
