function parse(text) {
  const n = Number(text);
  if (text.trim() === "" || !Number.isInteger(n)) {
    return null;
  }
  return n;
}

const lines = require("node:fs").readFileSync(0, "utf8").split("\n");
for (let i = 0; i < 2; i++) {
  const n = parse(lines[i] ?? "");
  if (n === null) {
    console.log("Not a number");
  } else {
    console.log(n * 2);
  }
}
