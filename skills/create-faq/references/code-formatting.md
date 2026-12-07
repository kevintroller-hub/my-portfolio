# Code Formatting

Rules for source blocks, inline code, and configuration examples in FAQ content.

## Source block language IDs

Always specify a language ID on every source block:

| Content type | Language ID |
|---|---|
| XML configuration | `xml` |
| JSON payload or config | `json` |
| YAML config files | `yaml` |
| Data transformation scripts | `[language-id]` |
| Java | `java` |
| Groovy | `groovy` |
| Shell / CLI commands | `bash` |
| SQL | `sql` |
| Log output / error messages | `text` |
| Generic text output | `text` |

## Inline code

Use backtick inline code for:
- Parameter names: `` `host` ``, `` `port` ``
- Values: `` `8081` ``, `` `true` ``, `` `myQueue` ``
- File names and paths: `` `artifact.json` ``, `` `src/main/config/` ``
- HTTP methods: `` `GET` ``, `` `POST` ``
- Status codes: `` `200` ``, `` `429` ``
- Environment variables: `` `CLIENT_ID` ``

Don't use backticks for:
- Product names (use plain text per `product-names.md`)
- General technical terms (REST, OAuth, TLS)
- Prose emphasis — use *bold* or don't emphasize

## Short code snippets in FAQ answers

For snippets of 1–3 lines that illustrate a concept, use a source block (not inline code):

```asciidoc
[source,xml]
----
<retrieve key="myKey" objectStore="MyObjectStore"/>
----
```

Don't put multi-line XML or JSON inline in prose with backticks.

## Maven/POM snippets

```asciidoc
[source,xml]
----
<dependency>
    <groupId>org.eclipse.paho</groupId>
    <artifactId>org.eclipse.paho.client.mqttv3</artifactId>
    <version>1.2.5</version>
</dependency>
----
```

## CLI commands

```asciidoc
[source,bash]
----
platform-cli asset upload --name "My Asset" --type rest-api
----
```

For commands with output, split into two blocks or use callouts:

```asciidoc
[source,bash]
----
curl -X GET https://api.example.com/v2/assets \
  -H "Authorization: Bearer $TOKEN" // <1>
----
<1> Replace `$TOKEN` with your access token.
```

## Placeholder conventions

Use `<PLACEHOLDER>` style (angle brackets, uppercase) for values the reader must supply:

```asciidoc
[source,bash]
----
curl https://api.example.com/v1/organizations/<ORG_ID>/stats
----
```

Don't use `YOUR_VALUE` style or `{placeholder}` (which may conflict with Asciidoc attribute syntax).
