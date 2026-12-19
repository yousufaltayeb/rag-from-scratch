import { resolve } from "node:path"
import {
  BoxRenderable,
  InputRenderable,
  InputRenderableEvents,
  ScrollBoxRenderable,
  TextRenderable,
  createCliRenderer,
} from "@opentui/core"

type Reply = { text: string; sources: string[] }

const COLORS = {
  accent: "#E0AF68",
  text: "#D5D9E5",
  dim: "#7A8197",
  border: "#3B4261",
}

const READY_HINT = "Enter to send   /chunk  /embed  /help  /quit"
const FRAMES = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]

const renderer = await createCliRenderer({ exitOnCtrlC: true })

const app = new BoxRenderable(renderer, {
  id: "app",
  width: "100%",
  height: "100%",
  flexDirection: "column",
  paddingLeft: 2,
  paddingRight: 2,
  paddingTop: 1,
})

const header = new TextRenderable(renderer, {
  id: "header",
  content: "RAG from scratch",
  fg: COLORS.accent,
  flexShrink: 0,
  marginBottom: 1,
})

const log = new ScrollBoxRenderable(renderer, {
  id: "log",
  flexGrow: 1,
  stickyScroll: true,
  stickyStart: "bottom",
})

const inputBox = new BoxRenderable(renderer, {
  id: "input-box",
  height: 3,
  flexShrink: 0,
  border: true,
  borderStyle: "rounded",
  borderColor: COLORS.border,
  paddingLeft: 1,
  paddingRight: 1,
})

const input = new InputRenderable(renderer, {
  id: "input",
  width: "100%",
  placeholder: "Ask about the book, or type / for a command",
  textColor: COLORS.text,
  cursorColor: COLORS.accent,
})

const status = new TextRenderable(renderer, {
  id: "status",
  content: "",
  fg: COLORS.dim,
  height: 1,
  flexShrink: 0,
  marginLeft: 1,
})

inputBox.add(input)
app.add(header)
app.add(log)
app.add(inputBox)
app.add(status)
renderer.root.add(app)
input.focus()

function addText(content: string, color: string, marginBottom: number) {
  log.add(new TextRenderable(renderer, { content, fg: color, marginBottom, width: "100%" }))
}

let busy = true
let label = "Loading models"
let frame = 0

function updateStatus() {
  if (renderer.isDestroyed) return
  if (busy) {
    status.content = `${FRAMES[frame % FRAMES.length]} ${label}`
    frame += 1
  } else {
    status.content = READY_HINT
  }
}

const spinner = setInterval(updateStatus, 100)
updateStatus()

const backend = Bun.spawn(["uv", "run", "python", "bridge.py"], {
  cwd: resolve(import.meta.dir, ".."),
  stdin: "pipe",
  stdout: "pipe",
  stderr: "pipe",
})
const backendErrors = new Response(backend.stderr).text()

function showReply(reply: Reply) {
  const hasSources = reply.sources.length > 0
  addText(reply.text, COLORS.text, 1)
  if (hasSources) {
    addText(`Retrieved from\n${reply.sources.map((source) => `  ${source}`).join("\n")}`, COLORS.dim, 1)
  }
  busy = false
  updateStatus()
}

async function readReplies() {
  const decoder = new TextDecoder()
  let buffer = ""
  for await (const bytes of backend.stdout) {
    buffer += decoder.decode(bytes, { stream: true })
    const lines = buffer.split("\n")
    buffer = lines.pop() ?? ""
    for (const line of lines) {
      showReply(JSON.parse(line))
    }
  }
  if (renderer.isDestroyed) return
  const errors = (await backendErrors).trim().split("\n").slice(-5).join("\n")
  addText(`The Python side stopped.\n${errors}`, COLORS.accent, 1)
  busy = false
  updateStatus()
}

input.on(InputRenderableEvents.ENTER, (value: string) => {
  const text = value.trim()
  if (text === "/quit" || text === "q") {
    renderer.destroy()
    return
  }
  if (text === "" || busy) return

  input.value = ""
  addText(`> ${text}`, COLORS.accent, 1)
  busy = true
  label = "Thinking"
  if (text.startsWith("/chunk")) label = "Chunking"
  if (text.startsWith("/embed")) label = "Embedding, this can take a minute"
  updateStatus()
  backend.stdin.write(`${JSON.stringify(text)}\n`)
  backend.stdin.flush()
})

readReplies()
await renderer.closed
clearInterval(spinner)
backend.kill()
process.exit(0)
