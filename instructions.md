# Python CLI Boilerplate Instructions

These instructions are for a Codex chat session working in a new Python CLI
application directory, such as `C:\Git\ExampleAppName`.

## Copy Boilerplate Files

Copy all files and directories from `C:\Git\PythonCliBoilerplate` into the
current working directory.

When copying files:

- Exclude `instructions.md`.
- Do not overwrite any file that already exists in the current working directory.
- Preserve the boilerplate directory structure.

## Determine Application Names

Determine the target application name from the current working directory name.

For example, if the current working directory is:

```text
C:\Git\ExampleAppName
```

Then the application names are:

```text
Display name: Example App Name
snake_case:   example_app_name
kebab-case:   example-app-name
```

Use the display name for human-readable text, `snake_case` for Python package
and module names, and `kebab-case` for Python project/package metadata.

## Rename Package Directory

Rename the copied package directory from:

```text
src\{{package_name}}
```

to the target application's `snake_case` package name.

For example:

```text
src\example_app_name
```

## Update Project Metadata

Update `pyproject.toml` so the project name uses the target application's
`kebab-case` name.

For example, change:

```toml
[project]
name = "python-cli-boilerplate"
```

to:

```toml
[project]
name = "example-app-name"
```

## Continue Customization

After copying and renaming the boilerplate, customize the application source,
tests, and README for the target application.
