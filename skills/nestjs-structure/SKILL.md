---
name: nestjs-structure
description: Keeps code in a NestJS project inside Nest's own structure - modules, providers and dependency injection, pipes, guards, interceptors, exception filters, lifecycle hooks, standalone application contexts. Use before creating or changing any file in a project that depends on @nestjs/core, including scripts, CLIs, jobs, evals and seeds that reuse the app's code, even when the request does not mention NestJS. Use when the user asks whether a file follows NestJS guidelines, where something should live, or asks for a review of a Nest project's structure. Not for a separate program that only calls the app from outside.
---

# NestJS structure

Nest builds the objects and runs the request pipeline. Code that builds its own copy of what the container already holds, or does in a handler what a pipe or guard does, drifts from what runs in production. Most structure mistakes are one of those two.

The project's own conventions win over this skill (a Clean Architecture ring that forbids Nest imports, for example). Read its `AGENTS.md`, `CLAUDE.md` or README first, and look at how a neighbouring file or service already does the same thing.

## Before writing a file

1. **Does it run inside the app, or call it from outside?** Only a program that plays an external client (an HTTP caller, for example) stays out of Nest. A script that uses the app's services, clients or config is inside.
2. **Does the container already hold what it needs?** Search for the token or class (`provide:`, `@Injectable`). If it does, inject it or `app.get()` it; do not build it again.
3. **Which building block does this job?** Use the table.
4. **Is a file of the same kind already there?** Before copying its shape, check that question 1 has the same answer for both.

## Where each job goes

| Job | Goes in | Why | Docs |
|---|---|---|---|
| Receive the request, return the response | Controller, thin; the work is delegated to a provider | Controllers handle HTTP and delegate the rest | `/providers` |
| Validate or transform input | Pipe. With a schema: `StandardSchemaValidationPipe` and `@Body({ schema })` | Validating inside the handler breaks single responsibility; a pipe that throws stops the handler from running | `/pipes` |
| Decide if the caller may proceed | Guard | A guard has that one responsibility, and runs before interceptors and pipes | `/guards` |
| Turn errors into responses | `HttpException` for the simple case; exception filter when many routes share the mapping | | `/exception-filters` |
| Behaviour around many handlers | Interceptor | | `/interceptors` |
| Build a client, a connection or a configured object | Provider with `useFactory` and `inject` | One instance, one configuration, replaceable in tests | `/fundamentals/dependency-injection` |
| Depend on an interface | `Symbol` or string token with `@Inject(TOKEN)` | Types and interfaces do not exist at runtime | `/fundamentals/dependency-injection` |
| Group a feature | Feature module that exports only what others need | Exported providers are the module's public interface; making everything global is not recommended | `/modules` |
| Close what was opened | `OnModuleDestroy` or `OnApplicationShutdown` | They run on `app.close()`, or on a signal only after `enableShutdownHooks()` | `/fundamentals/lifecycle-events` |
| Script, CLI, cron job, seed, eval | `NestFactory.createApplicationContext(Module)`, `app.get(TOKEN)`, then `app.close()` | Same container and configuration as the app, with no network listener | `/standalone-applications` |

Request order: middleware, guards, interceptors, pipes, handler, interceptors, exception filters. (`/faq/request-lifecycle`)

## Details that are easy to miss

- In a standalone context there is no request, so **middleware, guards, pipes and interceptors do not run**, not even when a controller method is called directly. Whatever they protect has to be covered another way there.
- Bind an enhancer globally with `APP_PIPE`, `APP_GUARD`, `APP_FILTER` or `APP_INTERCEPTOR` when it needs injection.
- Keep the default singleton scope. `REQUEST` scope spreads to everything that depends on the provider and creates an instance per request.
- In tests, use `Test.createTestingModule` and replace only the external edges with `overrideProvider`. A class that takes its dependencies in the constructor needs no module in a unit test.

## Signs that something is out of place

- `new SomeClient(...)`, `process.env` or a fixed region, URL or key outside a provider factory or the config reader.
- The same object built in `main.ts` or a module and again in a script.
- `safeParse`, `if (!body.x)` or a token check inside a route handler.
- A module that exports all its providers, or `@Global()` used to avoid an import.
- A script that never calls `app.close()` and has to be killed.

## When not to add Nest

Domain rules, pure functions and plain data need no decorator. Keep them as ordinary TypeScript and let a module connect them. A provider for a pure function only adds a step.

## Reviewing

For each finding give the file and line, the row or sign it breaks, what can go wrong because of it, and the smallest fix. Say when a deviation is deliberate and documented; that is not a finding.

## Source

Official docs, `github.com/nestjs/docs.nestjs.com`, read on 2026-12-16 (paths above are under `docs.nestjs.com`). The installed version decides: when in doubt, read the `.d.ts` in `node_modules/@nestjs`.
