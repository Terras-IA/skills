# Checklist: Terraform

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## TF-01 · Network exposure (CWE-284)

Security groups, firewall rules or NSGs open to 0.0.0.0/0 or ::/0 on administration or database ports, public IPs on instances, publicly accessible databases, missing private endpoints.

## TF-02 · Identity and access (CWE-269)

IAM policies with Action or Resource "*", Principal "*" in resource policies, long-lived access keys created in Terraform, roles assumable by any account, missing permission boundaries.

## TF-03 · Storage and encryption (CWE-311)

Buckets or containers with public ACLs or public access blocks off, encryption at rest disabled, no customer-managed keys for sensitive data, versioning off where deletion must be recoverable.

## TF-04 · Secrets and state (CWE-798)

Passwords and keys in variables defaults, tfvars or locals; outputs not marked sensitive; state stored locally or in a backend without encryption and locking (the state holds every secret).

## TF-05 · Logging and metadata (CWE-778)

Audit trails disabled or single-region, log file validation off, IMDSv1 allowed (http_tokens optional), TLS not enforced or obsolete minimum versions.
