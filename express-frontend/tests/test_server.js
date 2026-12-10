const assert = require("assert");
const app = require("../server");

assert.strictEqual(typeof app, "function", "Express app should be exported");
console.log("Express Frontend smoke test passed successfully!");
