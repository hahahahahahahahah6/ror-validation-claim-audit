# Documented identifier claim audit

Audits documented ror-identifier claims against statically inspected source.

```
ror-validation-claim-audit audit [repo] --json
python3 -m ror_validation_claim_audit audit [repo]
ror-validation-claim-audit --version
```

The audit returns 0 on pass, 2 for findings at the selected threshold, and 1 for usage or I/O errors. Use `--fail-on high` or `--fail-on medium`, repeat `--ignore PREFIX` to exclude paths, and use `--verbose` for counts. Source is parsed without execution.

```
documented-ror-validation-claim-false
documented-no-ror-validation-claim-false
```

## Limitations

A normalisation call extracts the identifier and never judges it.

A conversion call builds a resolver address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct pattern match is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is a two-digit checksum, and the library does not check it.

A mistyped check pair still passes the shape check.

Uppercase letters pass: 02MHBDP94 is accepted.

An underscore in the middle passes: 02m_hdp94 is accepted.

A trailing space fails the shape check.

A trailing newline passes the shape check.

An embedded newline fails the shape check.

A leading space fails the shape check.

A resolver form is accepted: https://ror.org/02mhbdp94 is accepted.

A trailing slash fails: https://ror.org/02mhbdp94/ is rejected.

An empty string fails the shape check.

A single-character slip in the body still passes the shape check.

A conversion call raises an error on invalid input instead of judging it.

Non-string input raises TypeError instead of judging.

The first character must be zero: 12mhbdp94 is rejected.

The last two characters must be digits: 02mhbdp9x is rejected.

The canonical alphabet excludes i, l, o and u, but the library still accepts them.

A bare resolver prefix is accepted: ror.org/02mhbdp94 is accepted.

A ten-character string fails the shape check.

## Phrase hazards

```
validate ror
```

The bare phrase above can describe a manual runbook step.

```
ror validation
```

The bare phrase above can describe a roadmap feature.

```
ror validator
```

The bare phrase above can describe a hosted web page.

```
ror check
```

The bare phrase above can describe a field-presence lint rule.

```
check ror
```

The bare phrase above can describe a manual runbook step.

```
verify ror
```

The bare phrase above can describe a visual account confirmation.

```
ror validation check
```

The bare phrase above can describe a field-presence check.

```
valid ror
```

The bare phrase above can appear as example output.

```
ror is valid
```

The bare phrase above can appear as example error text.

```
ror is invalid
```

The bare phrase above can name a configuration flag or column.

```
ror validity
```

The bare phrase above can describe a format without code.

```
ror format validation
```

The bare phrase above can describe a shape-only check.

```
validate ror format
```

The bare phrase above can name a specification section.

```
validate research organization registry id
```

The bare phrase above can describe a manual runbook step.

```
research organization registry id validation
```

The bare phrase above can describe a manual runbook step.

```
check research organization registry id
```

The bare phrase above can describe a manual runbook step.

```
verify research organization registry id
```

The bare phrase above can name a specification section.

```
research organization registry id check
```

The bare phrase above can name a reference-data checklist item.

```
research organization registry id validation check
```

The bare phrase above can describe a result from an external platform.

```
research organization registry id validator
```

The bare phrase above alone names a string without judging it.

```
ror
```

The bare phrase above alone does not claim a judgement.

```
research organization registry id
```

The bare phrase above alone does not claim a judgement.

```
research organization registry
```

The bare phrase above alone does not claim a judgement.

```
ror.org
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
digits
```

The bare phrase above alone does not claim a judgement.

```
prefix
```

The bare phrase above alone does not claim a judgement.

```
suffix
```

The bare phrase above alone does not claim a judgement.

## Matched phrases

```
validate ror
validates ror
validating ror
ror validation
ror validations
ror validator
ror validation check
ror check
check ror
verify ror
ror verification
ror is valid
ror is invalid
valid ror
invalid ror
ror validity
ror format validation
validate ror format
ror length validation
ror character validation
is valid ror
is ror valid
ror validation library
ror validation function
ror validation tool
checks ror
checking ror
verifies ror
verifying ror
validate research organization registry id
validates research organization registry id
validating research organization registry id
research organization registry id validation
research organization registry id validations
research organization registry id validator
research organization registry id validation check
research organization registry id check
check research organization registry id
verify research organization registry id
research organization registry id verification
research organization registry id is valid
research organization registry id is invalid
valid research organization registry id
invalid research organization registry id
research organization registry id validity
research organization registry id format validation
validate research organization registry id format
is valid research organization registry id
is research organization registry id valid
research organization registry id validation library
no ror validation
does not validate ror
no ror validator
no ror validation check
does not support ror validation
without ror validation
ror validation not supported
ror validation not available
cannot validate ror
cannot check ror
does not check ror
no ror check
does not verify ror
no ror verification
ror validation not implemented
does not validate ror format
no research organization registry id validation
does not validate research organization registry id
no research organization registry id validator
research organization registry id validation not supported
cannot validate research organization registry id
does not verify research organization registry id
no research organization registry id verification
research organization registry id validation not implemented
```

```
ror
research organization registry id
research organization registry
ror.org
identifier
digits
prefix
suffix
```

## Differentiation

Fetching a ROR record over the network (the registry-lookup family).

Reading a ROR ID out of text or a document (the extraction family).

Computing the two-digit check pair for a ROR ID (the checksum family).

Checking whether an affiliation string names a real organisation (the affiliation-matching family).

Checking whether a GRID identifier string is well-formed (the grid family).

Checking whether a string is a well-formed digital object identifier string (the doi family).

Checking whether a string is a well-formed handle-system string (the handle family).

Checking whether a string is a well-formed archival resource key (the ark family).

Checking whether a string is a well-formed uniform resource name (the urn family).

Checking whether a string is a well-formed preprint identifier string (the arxiv family).

Checking whether a string is a well-formed bare decimal integer string (the pmid family).

Checking whether a string is a well-formed PubMed Central ID string (the pmcid family).

Checking whether a string is a well-formed text-content string (the istc family).

Checking whether a string is a well-formed science-resource string (the cstr family).

Checking whether a string is a well-formed openalex string (the openalex family).

Checking whether a string is a well-formed authority-file string (the viaf family).

Checking whether a string is a well-formed wikidata string (the wikidata family).

Checking whether a string is a well-formed authority record string (the gnd family).

Checking whether a string is a well-formed archive string (the hal family).

Checking whether a string is a well-formed software-heritage string (the swh family).

Checking whether a string is a well-formed research-resource string (the rrid family).

Checking whether a string is a well-formed six-letter classification string (the cfi family).

Checking whether a creditor-reference string is well-formed (the creditor-reference family).

Reading a classification string out of a document (the classification-code-extraction family).

Looking a string up by its classification code (the classification-code-lookup family).

Assigning a new classification code to a string (the classification-code-assignment family).

Checking whether input is checked at all (the generic validation family).

Checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the ISBN-validation family).

Checking whether a serial number passes the ISSN check digit (the ISSN-validation family).

Checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).

Checking whether a universally unique identifier string is well-formed (the UUID-validation family).

Checking whether a version string is a well-formed semantic version (the semver-validation family).

Checking whether a hardware address string is well-formed (the MAC-address-validation family).

Checking whether a business identifier code string is well-formed (the BIC-validation family).

Checking whether a cron-expression string is well-formed (the cron-expression-validation family).

Turning a cron-expression string into a human-readable sentence (the cron-expression-description family).

Checking whether anything runs on a schedule (the scheduled-execution family).

Checking whether a date string is well-formed (the date-validation family).

Checking whether a call times out (the timeout family).

Checking whether a payment is processed (the payment-processing family).

Reading a card number out of a document (the credit-card-extraction family).

Checking whether a user is authenticated (the auth family).

Hashing a password (the password-hashing family).

Generating a password (the password-generation family).

Encrypting a PDF (the PDF-encryption family).

Sending an email (the email-sending family).

Sending a text message (the SMS-sending family).

Reading data out of a document (the document-extraction family).

Scanning a barcode (the barcode-scanning family).

Checking whether an email address is well-formed (the email-validation family).

Checking whether a phone number is well-formed (the phone-validation family).

Checking whether a password is strong (the password-strength family).

Checking whether a document matches a JSON Schema (the JSON-Schema-validation family).

Checking whether a card number is well-formed (the credit-card-validation family).

Checking whether a domain name is well-formed (the domain-validation family).

Checking whether a URL is well-formed (the URL-validation family).

Checking whether an IP address is well-formed (the IP-validation family).

Parsing JSON (the JSON-parsing family).

Matching a regular expression (the regex family).

Parsing a URL (the URL-parsing family).

Fetching a URL (the URL-fetching family).

Resolving a domain name (the DNS family).

Generating a barcode (the barcode-generation family).

Reading an account number out of a document (the account-extraction family).

Reading a vehicle identification number out of a document (the VIN-extraction family).

Decoding a vehicle identification number (the VIN-decoding family).

Looking up a vehicle identification number's history (the VIN-history-lookup family).

Checking whether a hex color string is well-formed (the hex-color-validation family).

Checking whether a researcher identifier string is well-formed (the ORCID-validation family).

Checking whether a name identifier string is well-formed (the ISNI-validation family).

Checking whether a chemical registry number string is well-formed (the CASRN-validation family).

Checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).

Checking whether a securities identifier string is well-formed (the ISIN-validation family).

Looking up a securities identifier's record (the ISIN-record-query family).

Reading a securities identifier out of a document (the ISIN-extraction family).

Checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a ROR ID).

Checking whether a device identifier string is well-formed (the IMEI-validation family).

Checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).

Checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).

Checking whether a music number string is well-formed (the ISMN-validation family).

Checking whether an audiovisual number string is well-formed (the ISAN-validation family).

Checking whether a release identifier string is well-formed (the GRid-validation family).

Checking whether a barcode number string is well-formed (the EAN-validation family).

Checking whether a serial number string is well-formed (the generic-serial-number family).

Checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).

Looking up a financial instrument identifier's record (the FIGI-record-query family).

Reading a financial instrument identifier out of a document (the FIGI-extraction family).

Checking whether a recording code string is well-formed (the ISRC-validation family).

Checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).

Checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).

Checking whether a Tron address string is well-formed (the Tron-address-validation family).

Checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).

Checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).

Checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).

Checking whether a transaction hash string is well-formed (the transaction-hash-validation family).

Checking whether a private key string is well-formed (the private-key-validation family).

Looking up a balance or transactions on a block explorer (the block-explorer family).

Generating an address (the address-generation family).

Reading an address out of a document (the address-extraction family).

Confirming receipt of a payment (the payment-receipt family).

Reading a spreadsheet (the spreadsheet-reading family).

Generating a spreadsheet (the spreadsheet-generation family).

Reading a Word document (the Word-reading family).

Generating a Word document (the Word-generation family).

Reading a presentation (the presentation-reading family).

Generating a presentation (the presentation-generation family).

Extracting text from a PDF (the PDF-extraction family).

Generating a PDF (the PDF-generation family).

Merging PDFs (the PDF-merging family).

Splitting a PDF (the PDF-splitting family).

Rotating a PDF (the PDF-rotation family).

Filling a PDF form (the PDF-form-filling family).

Watermarking a PDF (the PDF-watermarking family).

Redacting a PDF (the PDF-redaction family).

Compressing a PDF (the PDF-compression family).

Annotating a PDF (the PDF-annotation family).

Checking whether a container number string is well-formed (the container-number-validation family).

Checking whether a library identifier string is well-formed (the ISIL-validation family).

Checking whether a ship number string is well-formed (the IMO-validation family).

Checking whether a subscriber identity string is well-formed (the IMSI-validation family).

Checking whether a tax identifier string is well-formed (the VATIN-validation family).

Checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).

Checking whether a classification string is well-formed (the classification-validation family).

Checking whether a six-character classification string is well-formed (the CFI-validation family).
