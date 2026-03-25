# Setup

## What You Need

### Runtime

- Python 3
- `pip`
- OpenSSH client tools

### Tooling Used By The Project

The code enforces version checks for several external tools. If you want the project to run end to end, install versions compatible with the ranges implemented in code.

- Terraform `1.3.6` to `1.3.9`
- Ansible `2.11.0` to `2.12.10`
- AWS CLI up to `1.22.34`
- Azure CLI up to `2.44.1`
- Google Cloud SDK up to `413.0.0`
- `tpaexec` `22.15` to `23.16` for Always-On / PoT flows

### Platform Helpers

- `wget`, `tar`, `unzip`
- `gcc` and `python3-devel` on Linux for some dependency builds
- `vagrant` for VirtualBox flows
- `mech` plus VMware Workstation tooling for VMware flows
- Docker and Docker Compose for the functional test harness

## Install Python Dependencies

### Runtime Only

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

### Contributor / Validation Setup

```bash
python -m pip install -r requirements-dev.txt
python -m pip install -e .
```

## Optional: Use The Built-In Tool Installer

The project can install supported third-party binaries into `~/.edb-cloud-tools/bin`:

```bash
edb-deployment aws setup
```

After that, add the tool directory to your shell path:

```bash
export PATH="$PATH:$HOME/.edb-cloud-tools/bin"
```

## Cloud Authentication

The repository expects you to authenticate with provider-native CLIs before provisioning.

### AWS

```bash
aws configure
```

### Azure

```bash
az login --use-device-code
```

### Google Cloud

```bash
gcloud auth login <login-email> --no-launch-browser
gcloud config set project <project-id>
```

For `gcloud` and `gcloud-sql`, the code also expects a service-account JSON file when you pass `--gcloud-credentials`.

## Local Validation

### Smoke Test Without Cloud Spend

```bash
python scripts/smoke_test.py
```

or

```bash
make smoke-test
```

This validates CLI startup and JSON spec rendering across multiple deployment modes.

### Functional Test Harness

The functional test suite provisions real infrastructure. It is not a fast unit test.

For standard IaaS tests:

```bash
./tests/run.sh
```

The test entrypoint now generates an ephemeral SSH key pair under `tests/data/generated/` so the repository does not need to store a committed private key.

## Example Environment File

Copy values from `.env.example` into your shell or environment manager and replace placeholders with real credentials before running live deployments.

## Local Virtualization Notes

- VirtualBox mode requires `vagrant`
- VMware mode requires `mech`
- Both local lab modes check available host memory before creating the environment

See:

- [VMWARE.md](../VMWARE.md)
- [VIRTUALBOX.md](../VIRTUALBOX.md)
- [README-WIN.md](../README-WIN.md)
