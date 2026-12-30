// Match the longest runs of unchanged lines, then compare the gaps on either
// side. Index local lines once so we don't allocate a lines-by-lines table.
function changes(before, after) {
  const positions = new Map();
  for (let j = 0; j < after.length; j++) {
    if (!positions.has(after[j])) positions.set(after[j], []);
    positions.get(after[j]).push(j);
  }
  // Like difflib, don't use very common lines as anchors in a long file.
  if (after.length >= 200) {
    for (const [line, indexes] of positions) {
      if (indexes.length > 1 + Math.floor(after.length / 100)) positions.delete(line);
    }
  }

  function* compare(a, endA, b, endB) {
    if (a === endA && b === endB) return;
    let left = a, right = b, longest = 0;
    let previous = new Map();
    for (let i = a; i < endA; i++) {
      const current = new Map();
      for (const j of positions.get(before[i]) || []) {
        if (j < b) continue;
        if (j >= endB) break;
        const size = (previous.get(j - 1) || 0) + 1;
        current.set(j, size);
        if (size > longest) {
          longest = size;
          left = i + 1 - size;
          right = j + 1 - size;
        }
      }
      previous = current;
    }
    // Include common lines at either end of a match.
    while (left > a && right > b && before[left - 1] === after[right - 1]) {
      left--;
      right--;
      longest++;
    }
    while (left + longest < endA && right + longest < endB && before[left + longest] === after[right + longest]) {
      longest++;
    }
    if (!longest) {
      yield [a, endA, b, endB];
      return;
    }
    yield* compare(a, left, b, right);
    yield* compare(left + longest, endA, right + longest, endB);
  }

  return compare(0, before.length, 0, after.length);
}

function lines(text) {
  // Python's str.splitlines() treats CRLF as one break and drops the final empty field.
  const parts = text.split(/\r\n|[\n\r\v\f\x1c-\x1e\x85\u2028\u2029]/);
  if (parts.at(-1) === "") parts.pop();
  return parts;
}

function range(start, end) {
  if (end === start) return start + ",0";
  if (end === start + 1) return String(start + 1);
  return (start + 1) + "," + (end - start);
}

export function unifiedDiff(template, local, from, to) {
  const before = lines(template);
  const after = lines(local);
  const edits = [...changes(before, after)];
  if (!edits.length) return "";
  const output = ["--- " + from, "+++ " + to];
  for (let i = 0; i < edits.length;) {
    // Merge overlapping hunks, keeping three lines of context on each side.
    const start = i;
    const lead = Math.min(3, edits[i][0]);
    const a = edits[i][0] - lead, b = edits[i][2] - lead;
    i++;
    while (i < edits.length && edits[i][0] - edits[i - 1][1] <= 6) i++;
    const [, endA, , endB] = edits[i - 1];
    const tail = Math.min(3, before.length - endA);
    output.push("@@ -" + range(a, endA + tail) + " +" + range(b, endB + tail) + " @@");
    let cursor = a;
    for (const [oldStart, oldEnd, newStart, newEnd] of edits.slice(start, i)) {
      while (cursor < oldStart) output.push(" " + before[cursor++]);
      while (cursor < oldEnd) output.push("-" + before[cursor++]);
      for (let j = newStart; j < newEnd; j++) output.push("+" + after[j]);
    }
    while (cursor < endA + tail) output.push(" " + before[cursor++]);
  }
  return output.join("\n") + "\n";
}
