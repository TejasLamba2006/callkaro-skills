# `cku verified-numbers`

verified phone numbers (dashboard session)

### `cku verified-numbers list`

list numbers

```
cku verified-numbers list [options]

--json                             raw JSON
```

### `cku verified-numbers add`

add a number (sends an OTP)

```
cku verified-numbers add [options] <phoneNumber>

--json                             raw JSON
```

### `cku verified-numbers verify`

confirm a number with its OTP

```
cku verified-numbers verify [options] <phoneNumber>

--otp <code>                       OTP received
--json                             raw JSON
```

### `cku verified-numbers delete`

delete a number

```
cku verified-numbers delete [options] <id>

--yes                              skip the confirmation
--json                             raw JSON
```
