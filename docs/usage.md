# Usage

## Command Shape

```bash
edb-deployment <cloud> <sub-command> [project]
```

## Supported Targets

### Cloud / Managed

- `aws`
- `aws-pot`
- `aws-rds`
- `aws-rds-aurora`
- `azure`
- `azure-pot`
- `azure-db`
- `gcloud`
- `gcloud-pot`
- `gcloud-sql`

### Existing Or Local Infrastructure

- `baremetal`
- `vmware`
- `virtualbox`

## Core Workflow

1. Install or verify prerequisites
2. Inspect default specs
3. Configure a project
4. Provision infrastructure when required
5. Deploy database components
6. Inspect inventory, passwords, and logs
7. Destroy infrastructure and remove the workspace when done

## Inspect Default Specs

```bash
edb-deployment aws specs
edb-deployment baremetal specs --reference-architecture EDB-RA-2
```

## Example: AWS IaaS Reference Architecture

```bash
edb-deployment aws configure pgdemo \
  --reference-architecture EDB-RA-2 \
  --os RockyLinux8 \
  --pg-type PG \
  --pg-version 14 \
  --efm-version 4.6 \
  --aws-region us-east-2 \
  --ssh-pub-key ~/.ssh/id_rsa.pub \
  --ssh-private-key ~/.ssh/id_rsa \
  --edb-credentials "<username>:<password>"

edb-deployment aws provision pgdemo
edb-deployment aws deploy pgdemo
edb-deployment aws display pgdemo
edb-deployment aws passwords pgdemo
```

## Example: Managed Database Benchmark Path

```bash
edb-deployment aws-rds configure pgbench1 \
  --reference-architecture HammerDB-DBaaS \
  --pg-version 14 \
  --aws-region us-east-2 \
  --ssh-pub-key ~/.ssh/id_rsa.pub \
  --ssh-private-key ~/.ssh/id_rsa \
  --edb-credentials "<username>:<password>" \
  pgbench1

edb-deployment aws-rds provision pgbench1
edb-deployment aws-rds deploy pgbench1
```

## Example: Bare Metal Deployment

Dump and edit a spec first:

```bash
edb-deployment baremetal specs --reference-architecture EDB-RA-1 > baremetal-ra1.json
```

Then configure and deploy:

```bash
edb-deployment baremetal configure labra1 \
  --reference-architecture EDB-RA-1 \
  --pg-type EPAS \
  --pg-version 14 \
  --efm-version 4.6 \
  --ssh-private-key ~/.ssh/id_rsa \
  --spec baremetal-ra1.json \
  --edb-credentials "<username>:<password>"

edb-deployment baremetal deploy labra1
```

## Example: VirtualBox Lab

```bash
edb-deployment virtualbox configure vblab \
  --reference-architecture EDB-RA-1 \
  --pg-type PG \
  --pg-version 14 \
  --efm-version 4.6 \
  --mem-size 2048 \
  --cpu-count 1 \
  --ssh-pub-key ~/.ssh/id_rsa.pub \
  --ssh-private-key ~/.ssh/id_rsa \
  --edb-credentials "<username>:<password>"

edb-deployment virtualbox provision vblab
edb-deployment virtualbox deploy vblab
```

## Useful Operational Commands

```bash
edb-deployment aws list
edb-deployment aws show pgdemo
edb-deployment aws logs pgdemo
edb-deployment aws ssh pgdemo pg1
edb-deployment aws destroy pgdemo
edb-deployment aws remove pgdemo
```

## Optional Deployment Hooks

You can wrap custom automation around the main playbook:

```bash
edb-deployment aws deploy pgdemo \
  --pre-deploy-ansible custom-pre.yml \
  --post-deploy-ansible custom-post.yml
```

## PoT / Always-On Notes

Always-On flows require additional inputs such as:

- Route53 credentials
- email identifier
- `tpaexec` binary path
- `tpaexec` subscription token

Those are only documented here because they are explicitly required by the code for `EDB-Always-On-*` architectures.
