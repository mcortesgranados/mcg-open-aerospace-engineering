package org.openaerospace.registry.web;

import org.springframework.http.MediaType;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

/**
 * The API has no root mapping by design — without this controller, opening
 * http://localhost:8080/ returns the Spring whitelabel 404 page, which reads
 * like a failure when nothing is broken. This page states what the service is
 * and links the endpoints that do exist.
 */
@RestController
public class LandingController {

    private static final String PAGE = """
            <!DOCTYPE html>
            <html lang="en">
            <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>NASA repository registry API</title>
            <style>
              body{margin:0;padding:32px 20px;background:#fafbfc;color:#23272f;
                   font-family:'Segoe UI',Arial,sans-serif;line-height:1.6}
              .wrap{max-width:820px;margin:0 auto;background:#fff;border:1px solid #e0e0e0;
                    border-radius:10px;padding:24px 28px;box-shadow:0 6px 18px rgba(21,101,192,.08)}
              .eyebrow{color:#1565c0;font-size:11.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
              h1{color:#1565c0;font-size:26px;margin:6px 0 10px}
              h2{color:#2e7d32;font-size:16px;margin:22px 0 8px}
              p{margin:0 0 10px;color:#37474f}
              code{font-family:Consolas,'Courier New',monospace;font-size:.92em;background:#f3f5f7;
                   border:1px solid #e6e9ed;border-radius:3px;padding:1px 5px;color:#0d47a1}
              table{width:100%;border-collapse:collapse;font-size:14px;margin-top:6px}
              th{text-align:left;padding:8px 10px;border:1px solid #ccc;background:#f6f8fa;
                 color:#1565c0;font-size:11px;letter-spacing:.05em;text-transform:uppercase}
              td{padding:8px 10px;border:1px solid #ccc;vertical-align:top}
              td:first-child{white-space:nowrap}
              a{color:#1565c0;text-decoration:none;font-weight:600}
              a:hover{text-decoration:underline}
              .note{background:#e3f2fd;border-left:4px solid #1976d2;border-radius:6px;
                    padding:12px 16px;margin-top:18px;font-size:14px}
            </style>
            </head>
            <body>
            <div class="wrap">
              <div class="eyebrow">Open Aerospace Engineering &middot; Project 05</div>
              <h1>NASA repository registry API</h1>
              <p>Read-only JSON service over the MS Access table <code>nasa_github_repositories</code>:
                 636 public repositories of the <code>nasa</code> GitHub organisation, captured 2026-11-29.</p>

              <h2>Endpoints</h2>
              <table>
                <tr><th>Endpoint</th><th>What it returns</th></tr>
                <tr><td><a href="/api/repositories?size=10">/api/repositories</a></td>
                    <td>Paged rows. Parameters: <code>q</code>, <code>language</code>, <code>license</code>,
                        <code>age_unit</code>, <code>sort</code>, <code>dir</code>, <code>page</code>, <code>size</code>.</td></tr>
                <tr><td><a href="/api/filters">/api/filters</a></td>
                    <td>Distinct languages, licenses and age units for building filter controls.</td></tr>
                <tr><td><a href="/api/stats">/api/stats</a></td>
                    <td>Totals, missing-language and missing-license counts, top-10 groupings.</td></tr>
              </table>

              <h2>User interface</h2>
              <p>The React client runs separately on <a href="http://localhost:5173">http://localhost:5173</a>
                 and proxies <code>/api</code> here. This page is the API only.</p>

              <div class="note">
                This application has <strong>no root page of its own</strong> other than this index; a 404 on
                <code>/</code> before this controller existed was expected behaviour, not a fault. Unknown paths
                still return 404 &mdash; for example <a href="/api/nope">/api/nope</a>.
              </div>
            </div>
            </body>
            </html>
            """;

    @GetMapping(value = "/", produces = MediaType.TEXT_HTML_VALUE)
    public String index() {
        return PAGE;
    }
}
