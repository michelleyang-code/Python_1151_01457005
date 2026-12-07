import sys

def solve():
  data = sys.stdin.read().split()
  if not data:
    return

  n = int(data[0])
  q = int(data[1])

  multipliers = [0] * (n + 1)
  idx = 2
  for i in range(1, n + 1):
    multipliers[i] = int(data[idx])
    idx += 1

  avail = [0] * (n + 1)
  out_lines = []

  for _ in range(q):
    arrival = int(data[idx])
    duration = int(data[idx + 1])
    max_wait = int(data[idx + 2])
    idx += 3

    best_machine = -1
    best_start = 0
    best_finish = 0

    for m_id in range(1, n + 1):
      start = avail[m_id] if avail[m_id] > arrival else arrival
      if start - arrival <= max_wait:
        finish = start + duration * multipliers[m_id]
        if best_machine == -1 or finish < best_finish:
          best_machine = m_id
          best_start = start
          best_finish = finish

    if best_machine == -1:
      out_lines.append("REJECTED")
    else:
      avail[best_machine] = best_finish
      out_lines.append(f"{best_machine} {best_start} {best_finish}")

  sys.stdout.write("\n".join(out_lines) + "\n")


if __name__ == "__main__":
  solve()