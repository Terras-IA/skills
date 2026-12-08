# Checklist: Ruby / Rails

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## RB-01 · Injection (SQL / command / code) (CWE-89)

ActiveRecord where/order/pluck/find_by_sql with interpolated strings, system/exec/backticks/IO.popen with interpolation, Kernel#open on user input (runs "|cmd"), eval/send/constantize driven by params.

## RB-02 · Mass assignment and strong parameters (CWE-915)

params.permit!, to_unsafe_h, permit of role/admin/owner attributes, update(params[:user]) without require/permit.

## RB-03 · Views and XSS (CWE-79)

html_safe, raw, <%== on user data, link_to with a user-controlled URL (javascript: scheme), content_tag with escape: false, JSON rendered into script tags without json_escape.

## RB-04 · CSRF, sessions and redirects (CWE-352)

protect_from_forgery missing or skipped on session controllers, cookie store secrets committed, redirect_to params or request.referer, allow_other_host: true.

## RB-05 · Deserialization and files (CWE-502)

Marshal.load, YAML.unsafe_load, Oj.load outside :strict on untrusted data; send_file or File.read with paths from params; Active Storage files served inline with a user-chosen content type.

## RB-06 · Authorization (CWE-639)

Records loaded with Model.find(params[:id]) instead of current_user.records.find (IDOR), Pundit/CanCan checks missing on some actions (verify_authorized), admin namespaces without a before_action.
