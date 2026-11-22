# Application Logs and Issue Feedback

Applies to Qoder Desktop. `~/Library/Application Support/Qoder/` and `QoderCN/` (same directory names on Windows) belong to Qoder IDE and are unrelated. See [source records](sources.md) for the verification date.

## Log locations

| System | Log root directory |
| --- | --- |
| macOS | `~/Library/Application Support/<directory name>/logs/` |
| Windows | `%APPDATA%\<directory name>\logs\` |

Directory names: `com.qoder.app.stable` for the international version and `com.qodercn.app.stable` for Qoder CN; for Canary, replace `stable` with `canary`.

- Each launch creates a new subdirectory whose name begins with the launch time; the newest one is the current run. Subdirectories older than 7 days are automatically cleaned up.
- On Windows, if the data location was changed under Settings → General → Local data, logs follow the data to the new location; click “Open folder” to go there directly.

## Find logs by scenario

All files below are inside a run subdirectory; after reproducing an issue, inspect the newest subdirectory.

| Scenario | Check first | Then check |
| --- | --- | --- |
| Connector / MCP cannot connect, times out, tools do not appear, or authentication fails | `mcp/`: one `.log` per connector. The file name is an internal ID rather than the connector name; locate it by modification time or by searching for the service name inside files. `router.log` is the routing summary | Lines containing `[MCP]` in `main.log` |
| Plugin / Skill does not take effect after installation, update, or enablement | Lines containing `[Extension]` or `[PluginInventory]` in `main.log` | `qodercli/qoder-agent-sdk.log` (records of the Agent loading extensions); built-in App plugins have separate files under `app-plugin/` |
| SSH connection fails, or remote execution environment installation/startup fails | Lines containing `[RemoteSsh]` in local `main.log` | `~/.qoder/logs/runs/<run ID>/qodercli.log` on the remote host (`~/.qoder-cn/` for Qoder CN), which records remote Agent execution |

If an error on the Extensions page includes “Diagnostic information,” that text is usually more direct than the logs and can be checked first.

## Send to official support for investigation

When official assistance is needed, prefer “Issue feedback” and do not manually package logs: use the `?` button at the lower right of the main window, or “More actions” → “Issue feedback” at the upper right of the Extensions page. The submission automatically includes logs from the current run and selected screenshots, then returns a feedback ID. Submitting feedback from an SSH session also collects the relevant remote logs; if the remote connection is down, only local logs are attached.
