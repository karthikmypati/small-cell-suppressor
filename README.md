# Small Cell Suppressor

Hide low nonzero count cells and one additional positive cell when a single hidden value could be inferred from a row total. Only independent rows are considered.

Use synthetic or approved local data. Keep real logs, identifiers and credentials out of version control. This is a focused review aid, and its results require human verification.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
{
  "minimum": 5,
  "rows": [
    [
      2,
      7,
      8
    ],
    [
      2,
      3,
      10
    ],
    [
      0,
      9,
      5
    ]
  ]
}
~~~

## Expected output

~~~json
[
  [
    null,
    null,
    8
  ],
  [
    null,
    null,
    10
  ],
  [
    0,
    9,
    5
  ]
]
~~~

## Second case

For this input

~~~json
{
  "minimum": 3,
  "rows": [
    [
      1,
      0
    ]
  ]
}
~~~

the result is

~~~json
[
  [
    null,
    0
  ]
]
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.
