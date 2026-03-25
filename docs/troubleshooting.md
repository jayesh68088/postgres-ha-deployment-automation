# Troubleshooting

## Version Check Failures

### Symptom

The CLI exits before provisioning and reports an unsupported Terraform, Ansible, or cloud CLI version.

### Why It Happens

The repository pins supported version ranges in code.

### What To Do

- run `edb-deployment <cloud> setup`
- or install tool versions that match the ranges documented in `docs/setup.md`

## `Project <name> already exists`

### Why It Happens

`configure` refuses to overwrite an existing workspace by default.

### What To Do

- use `--force` with `configure`
- or remove the existing project after destroying infrastructure

## `Some cloud resources seem to be still present`

### Why It Happens

`remove` checks for remaining infrastructure and refuses to delete the project directory if resources still exist.

### What To Do

```bash
edb-deployment <cloud> destroy <project>
edb-deployment <cloud> remove <project>
```

## Image / Instance Type Availability Errors

### Why It Happens

The code checks provider APIs for region compatibility before or during provisioning.

### What To Do

- pick a different region
- dump default specs with `specs`
- lower or change instance types in your override JSON

## SSH Connectivity Problems

### Common Causes

- wrong SSH key path
- inventory not generated because provisioning did not complete
- local `ssh-agent` or filesystem permissions issues

### What To Do

- inspect `inventory.yml`
- inspect the project log file
- verify the private key exists and matches the configured user
- use `edb-deployment <cloud> display <project>` to confirm hostnames

## Bare Metal Deployment Fails Early

### Why It Happens

Bare metal mode requires real IPs in the spec file and a reachable SSH user.

### What To Do

- start from `edb-deployment baremetal specs --reference-architecture ...`
- fill in `public_ip`, `private_ip`, and optional `ssh_user`
- verify host reachability outside the tool first

## VirtualBox / VMware Lab Fails Before Provisioning

### Why It Happens

The local lab modes enforce host-memory checks based on the selected reference architecture.

### What To Do

- reduce `--mem-size`
- choose a smaller reference architecture
- free memory before provisioning

## Always-On / PoT Configure Errors

### Symptom

The CLI says `--tpaexec-bin` and `--tpaexec-subscription-token` are mandatory.

### Why It Happens

`EDB-Always-On-*` architectures explicitly require TPAexec in code.

### What To Do

Pass:

- `--tpaexec-bin`
- `--tpaexec-subscription-token`
- Route53 credentials
- `--email-id`

## Functional Tests Fail Immediately

### Why It Happens

The integration suite is not a pure unit test. It needs:

- Docker
- cloud authentication
- real EDB credentials
- optional TPAexec sources for BDR/Always-On tests

### What To Do

- use `python scripts/smoke_test.py` first
- only run `tests/run.sh` when you actually want a live integration run

## GitHub Publish Blocked

### Why It Happens

This environment does not currently expose GitHub CLI or a visible GitHub token.

### What To Do

Follow `PUBLISH_TO_GITHUB.md` to publish manually from PowerShell.
