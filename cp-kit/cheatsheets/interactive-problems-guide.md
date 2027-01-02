# Interactive Problems Survival Guide

Common pitfalls that cause `Idleness Limit Exceeded` (IDLE) verdicts on Codeforces and AtCoder, and how to avoid them.

## Flushing Stdout

Beginners often forget that competitive programming platforms enforce a strict "idleness limit": if your program stops producing output and waits for input without flushing stdout, the judge kills your solution.

### Python

- **Always use `flush=True`** with `print()` when you need to interactively send data:

  ```python
  print(response, flush=True)
  ```

- **Alternative**: Call `sys.stdout.flush()` after `print()`, or use `sys.stdout.write()` followed by `sys.stdout.flush()`.

- **Best practice**: Use `print(..., flush=True)` for all interactive communication. In PyPy3, `print()` without `flush=True` may buffer output and cause IDLE verdicts.

### C++

- **`std::endl`** inserts a newline **and** flushes the buffer:

  ```cpp
  std::cout << response << std::endl;
  ```

- **`std::cout.flush()`** flushes without a newline:

  ```cpp
  std::cout << response << std::endl << std::flush;  // or just std::cout.flush()
  ```

- **`std::ios_base::sync_with_stdio(false)`** + **`std::cin.tie(nullptr)`** can speed up I/O but **does not** auto-flush after every `std::cout << ...`. You must still flush manually for interactive problems.

- **Preferred**: Use `std::endl` or explicitly `std::cout.flush()` after each interactive query/output.

### Java

- **`PrintWriter` with auto-flush** or **`System.out.flush()`**:

  ```java
  PrintWriter out = new PrintWriter(System.out, true);  // auto-flush enabled
  out.println(response);
  ```

  Or manually:

  ```java
  System.out.println(response);
  System.out.flush();
  ```

- **`BufferedWriter`** does **not** auto-flush. wrap it in a `PrintWriter(true)` or call `.flush()` explicitly after each write.

## Avoid `sys.stdin.read()` Bulk I/O in Interactive Problems

In interactive problems, you are typically reading one verdict or one response at a time. Using `sys.stdin.read()` to slurp the entire input can cause your program to read past the expected interaction point and miss subsequent prompts.

- **Do**: Use `input()` or `sys.stdin.readline()` to read one line at a time.
- **Don't**: Use `sys.stdin.read()` or `sys.stdin.buffer.read()` to read everything at once unless you are at the very start of the program (reading initial `N`, etc.).

Example pattern:

```python
import sys

def interactive_solve():
    # Read initial input if needed
    n = int(input())
    
    # Interactive queries
    print(x, flush=True)
    verdict = input()  # Read one response at a time
    # ... continue interaction
```

## Query-Limit Binary Search

Some interactive problems limit the number of queries you can make (e.g., at most \(\log_2 N + 1\) queries for a binary search). Forgetting the limit causes you to exceed it and get WA or IDLE.

- **Plan your binary search carefully**: know the maximum number of queries allowed.
- **Count your queries** and abort early if you approach the limit.
- **Use the standard binary search pattern** that minimizes queries (typically \(\lceil \log_2 N \rceil\) iterations).

## Local FIFO / Pipe Testing

When testing interactive programs locally, you can simulate the judge's piping behavior using Unix pipes or FIFOs.

### Using a FIFO (named pipe)

```bash
# Create a FIFO
mkfifo judge_input

# Run your program, feeding input from the FIFO and capturing stdout
python3 my_interactive_sol.py < judge_input > my_output.txt

# Feed queries into the FIFO from another process
# echo "3" > judge_input  # sends "3\n" to the pipe
```

### Using a regular pipe

```bash
# Pipe a script's output into your program
bash run_judge_queries.sh | python3 my_interactive_sol.py > my_output.txt
```

### Checklist for local testing

- [ ] Does your program flush stdout after every interactive print/query?
- [ ] Does your program read one line at a time with `input()` / `readline()`?
- [ ] Can you reproduce the interaction pattern using `mkfifo` or a shell pipe?
- [ ] Does the program terminate gracefully when the judge closes stdin?

## Quick Reference Table

| Language | Flush Print | Flush Manual | Read One Line |
|---|---|---|---|
| Python 3 | `print(x, flush=True)` | `sys.stdout.flush()` | `input()` / `sys.stdin.readline()` |
| C++20 | `std::cout << x << std::endl` | `std::cout.flush()` | `std::cin >> x` / `std::getline` |
| Java 21 | `PrintWriter(out, true)` / `System.out.flush()` | `out.flush()` | `BufferedReader.readLine()` / `Scanner.nextLine()` |