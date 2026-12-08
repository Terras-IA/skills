# Checklist: C# / .NET

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## CS-01 · Injection (SQL / LDAP / OS / XPath) (CWE-89)

SqlCommand or CommandText built with + or $"...", FromSqlRaw/ExecuteSqlRaw with interpolated strings, Dapper with interpolated SQL, DirectorySearcher filters built from strings, Process.Start through cmd or powershell with user input.

## CS-02 · Unsafe deserialization (CWE-502)

BinaryFormatter, SoapFormatter, NetDataContractSerializer, LosFormatter, ObjectStateFormatter, Json.NET TypeNameHandling other than None, JavaScriptSerializer with SimpleTypeResolver, ViewState without MAC.

## CS-03 · XML, XSLT and parser hardening (CWE-611)

XmlDocument/XmlReader with DtdProcessing.Parse or an XmlUrlResolver, XslCompiledTransform with EnableScript or TrustedXslt, XPath built from strings.

## CS-04 · ASP.NET Core authentication and authorization (CWE-862)

Controllers or minimal API endpoints without [Authorize] or RequireAuthorization and no fallback policy, [AllowAnonymous] on sensitive actions, missing resource-based authorization (BOLA), JwtBearer with ValidateIssuer/Audience/Lifetime/IssuerSigningKey disabled.

## CS-05 · Model binding and over-posting (CWE-915)

EF entities bound directly from the request (TryUpdateModelAsync, [FromBody] Entity), writable IsAdmin/Role/OwnerId properties, missing DTOs or [Bind] lists, JsonPatchDocument applied to entities.

## CS-06 · XSS, CSRF and cookies (CWE-79)

Html.Raw, HtmlString or (MarkupString) on user data, [IgnoreAntiforgeryToken] or DisableAntiforgery on cookie-authenticated endpoints, cookies without Secure/HttpOnly/SameSite, open redirects without LocalRedirect or Url.IsLocalUrl.

## CS-07 · Cryptography and secrets (CWE-327)

MD5/SHA1/DES/TripleDES/ECB, System.Random for tokens instead of RandomNumberGenerator, custom password hashing instead of PasswordHasher/PBKDF2/Argon2, connection strings or keys in appsettings.json instead of user secrets, Key Vault or environment, Data Protection keys not persisted or not protected.

## CS-08 · TLS, SSRF and HttpClient (CWE-295)

ServerCertificateCustomValidationCallback returning true, obsolete SslProtocols, HttpClient calls to user-supplied URLs without allow-list, new HttpClient per request instead of IHttpClientFactory, missing timeouts.

## CS-09 · Errors, logging and configuration (CWE-209)

UseDeveloperExceptionPage or detailed errors outside Development, exception messages returned to clients, secrets or personal data in ILogger messages, Swagger exposed in production, missing UseHsts/UseHttpsRedirection, permissive CORS (AllowAnyOrigin, SetIsOriginAllowed(_ => true)).

## CS-10 · Files, uploads and resource limits (CWE-22)

Path.Combine with IFormFile.FileName or request values, uploads stored under wwwroot, missing size limits (RequestSizeLimit, MultipartBodyLengthLimit), Regex on user input without a timeout (ReDoS), unbounded pagination.
