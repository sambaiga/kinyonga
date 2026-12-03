-- The three blocks of a kinyonga one-pager, for Typst:
--
--   ::: key                          a key box (the one-sentence summary, or what follows)
--   ::: {.grid columns="1fr 1fr"}    a grid: each child div is a cell, or each block when there is none
--   ::: sources                      the sources line, small and slate
--
-- Each div becomes a call of a function defined in typst/typst-show.typ, so the drawing lives in one place and reads
-- the brand. Other formats get the divs unchanged.

local function raw(text)
  return pandoc.RawBlock("typst", text)
end

-- Wrap blocks as the content argument of a Typst function call: #name[ ... ]
local function call(name, blocks)
  local out = pandoc.List({ raw("#" .. name .. "[") })
  out:extend(blocks)
  out:insert(raw("]"))
  return out
end

-- The columns of a grid: a count ("2") becomes that many equal fractions, anything else ("1fr 1.2fr") is split on spaces.
local function columns(spec)
  local count = tonumber(spec)
  local parts = {}
  if count then
    for _ = 1, count do
      table.insert(parts, "1fr")
    end
  else
    for part in string.gmatch(spec, "%S+") do
      table.insert(parts, part)
    end
  end
  return "(" .. table.concat(parts, ", ") .. ",)"
end

local function grid(el)
  local cells = pandoc.List()
  for _, block in ipairs(el.content) do
    if block.t == "Div" then
      cells:insert(block.content)
    end
  end
  if #cells == 0 then
    for _, block in ipairs(el.content) do
      cells:insert(pandoc.List({ block }))
    end
  end
  local gutter = el.attributes["gutter"] or "12pt"
  local out = pandoc.List({ raw("#kn-grid(columns: " .. columns(el.attributes["columns"] or "2") .. ", gutter: " .. gutter .. ",") })
  for _, cell in ipairs(cells) do
    out:insert(raw("["))
    out:extend(cell)
    out:insert(raw("],"))
  end
  out:insert(raw(")"))
  return out
end

function Div(el)
  if not FORMAT:match("typst") then
    return nil
  end
  if el.classes:includes("key") then
    return call("kn-key", el.content)
  end
  if el.classes:includes("sources") then
    return call("kn-sources", el.content)
  end
  if el.classes:includes("grid") then
    return grid(el)
  end
  return nil
end
