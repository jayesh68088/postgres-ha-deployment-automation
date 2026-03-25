# Architecture

## Overview

`edb-deployment` is a Python CLI that turns a high-level deployment choice into a repeatable project workspace, infrastructure plan, and database deployment workflow.

It supports four broad execution modes:

- IaaS deployments on AWS, Azure, and Google Cloud
- Managed database benchmarking/deployment support for AWS RDS/Aurora, Azure Database for PostgreSQL, and Google Cloud SQL
- Existing-host deployment on bare metal or prebuilt VMs
- Local lab environments on VMware Workstation and VirtualBox

## System Components

| Component | Purpose |
| --- | --- |
| `edb-deployment` CLI | Parses commands, validates arguments, selects the correct project type |
| `Commander` | Dispatches subcommands such as `configure`, `provision`, `deploy`, and `destroy` |
| `Project` subclasses | Implement cloud-specific and platform-specific behavior |
| Specification modules | Define default instance sizing, disk layout, OS images, and validation rules |
| `edb-terraform` integration | Converts normalized infrastructure data into Terraform project files |
| Terraform wrapper | Runs `init`, `apply`, `destroy`, and state/resource inspection |
| Ansible wrapper | Installs required collections, runs playbooks, and renders inventory views |
| `tpaexec` wrapper | Handles PoT / Always-On flows that rely on TPAexec rather than only Ansible |
| Template renderer | Produces `inventory.yml`, `config.yml`, `ssh_config`, `add_host.sh`, and local Vagrant assets |
| Functional test suite | Exercises configure/provision/deploy flows and validates live services over SSH |

## Provisioning And Deployment Flow

```mermaid
flowchart TD
    A[CLI command] --> B[Commander]
    B --> C[Project subclass]
    C --> D[Load default spec]
    D --> E[Merge user overrides]
    E --> F[Write project workspace]
    F --> G[Build terraform_vars.json]
    G --> H[Render edb-terraform output]
    H --> I[terraform init/apply]
    I --> J[servers.yml outputs]
    J --> K[Render inventory.yml and ssh_config]
    K --> L[ansible-playbook or tpaexec deploy]
    L --> M[Display inventory, passwords, endpoints]
```

## Data Flow

1. `configure` creates a project directory under `~/.edb-deployment/<cloud>/<project>`.
2. The CLI merges built-in platform specs with optional user JSON overrides.
3. The project stores normalized runtime artifacts such as:
   - `ansible_vars.json`
   - `terraform_vars.json`
   - `state.json`
   - `playbook.yml`
   - `inventory.yml` after provisioning
4. Terraform output is normalized through `servers.yml`.
5. Jinja templates consume that output to generate SSH configuration and Ansible inventory.
6. Deployment-time passwords are persisted under `.edbpass/`.

## Automation Flow

### Configure

- Validates the requested cloud, reference architecture, database type, OS, and sizing inputs
- Copies or generates SSH keys
- Builds Terraform and Ansible variable files
- Copies reference architecture playbooks into the project workspace
- Checks image and instance availability for supported cloud modes

### Provision

- Runs Terraform initialization and apply
- Updates `state.json`
- Waits for infrastructure availability through provider CLIs where implemented
- Renders `inventory.yml`, `ssh_config`, and `add_host.sh`
- For PoT / Always-On flows, invokes `tpaexec relink` and `tpaexec provision`

### Deploy

- Installs the required Ansible collection unless explicitly skipped
- Builds safe deployment-time `extra_vars`
- Executes optional pre-deploy and post-deploy playbooks
- Runs the main reference architecture playbook or `tpaexec deploy`
- Extracts inventory data for operator-friendly output

### Destroy / Remove

- `destroy` tears down provisioned infrastructure
- `remove` deletes the local project workspace after verifying resources are gone

## Database And Storage Flow

### IaaS Architectures

- PostgreSQL or EDB Postgres Advanced Server nodes are provisioned as VMs
- Additional data and WAL volumes are modeled explicitly in the spec layer
- Backup nodes are deployed with Barman where the reference architecture includes them
- PEM monitoring hosts are created as separate nodes when enabled

### Managed Database Modes

- AWS RDS/Aurora, Azure Database for PostgreSQL, and Google Cloud SQL flows treat the database tier as managed infrastructure
- The tooling still provisions supporting hosts such as PEM or HammerDB clients where appropriate
- Database engine parameters for benchmark scenarios are generated from shirt-size inputs

## Replication And HA Logic

The project contains real evidence of multiple HA patterns:

- `EDB-RA-2`: three-node Postgres/EPAS layout with synchronous replication and EDB Failover Manager
- `EDB-RA-3`: `EDB-RA-2` plus three Pgpool-II nodes for connection routing
- `EDB-RA`: PoT-style three-node synchronous topology
- `EDB-Always-On-Silver`: BDR-based multi-node EPAS topology with pgbouncer / HARP
- `EDB-Always-On-Platinum`: larger BDR topology with witness node, dual backup servers, and additional pooler nodes

The test suite validates several HA behaviors directly:

- primary versus standby write state through `pg_is_in_recovery()`
- EFM node status
- Barman health checks
- Pgpool-II listener status
- HARP leader selection
- pgbouncer connectivity to the correct BDR leader

## Monitoring And Logging

- Project logs are written under `~/.edb-deployment/log/<cloud>/<project>.log`
- Deployment state is tracked in `state.json`
- PEM is deployed in reference architectures that include centralized monitoring
- Functional tests validate service status for PostgreSQL/EPAS, PEM agent, PEM server, Barman, EFM, Pgpool-II, and HARP

## Deployment Mode Summary

| Mode | Infra engine | Deployment engine | Notes |
| --- | --- | --- | --- |
| AWS / Azure / GCloud | Terraform via `edb-terraform` | Ansible | Main IaaS path |
| AWS PoT / Azure PoT / GCloud PoT | Terraform via `edb-terraform` | Ansible and optionally `tpaexec` | Used for PoT / Always-On variants |
| AWS RDS / Aurora | Terraform | Ansible | Managed DB plus support-node automation |
| Azure DB / GCloud SQL | Terraform | Ansible | Managed DB plus support-node automation |
| Bare metal | None | Ansible | Existing hosts only |
| VMware Workstation | Mech / local VM tooling | Ansible | Local lab path |
| VirtualBox | Vagrant | Ansible | Local lab path |

## Evidence-Based Constraints

- Tool versions are intentionally pinned in code, especially for Terraform, Ansible, and provider CLIs.
- The repository relies on shell execution and local CLI tools rather than a hosted control plane.
- Monitoring and HA claims above come from concrete playbooks, templates, and functional tests, not inferred marketing language.
