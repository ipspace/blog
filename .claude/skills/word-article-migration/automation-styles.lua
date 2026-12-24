-- Used by docx2md-automation.py. Map the paragraph styles of the 2016/2017 automation-site Word template to blog Markdown
-- code -> fenced code block (consecutive paragraphs merged), Info/More -> note info, Note -> note,
-- Warn -> note warn, Heading 1 (article title) dropped, Heading 2/3 -> ###/####
local NBSP = '\u{00A0}'
local BOX = { Info = 'note info', More = 'note info', Note = 'note', Warn = 'note warn', Important = 'note' }

local function style(b)
  if b.t == 'Div' then return b.attr.attributes['custom-style'] end
end

local function code_text(blocks)
  local lines = {}
  for _, b in ipairs(blocks) do
    local t = pandoc.utils.stringify(b):gsub(NBSP, ' '):gsub('%s+$', '')
    table.insert(lines, t)
  end
  return table.concat(lines, '\n')
end

-- the Info/Note box icons (LAMP.png...) are decorations
function Image(i)
  return {}
end

function Span(s)
  if s.attr.attributes['custom-style'] then return s.content end
end

function BulletList(l)
  for i, item in ipairs(l.content) do
    local flat = {}
    for _, b in ipairs(item) do
      if b.t == 'Div' then
        for _, x in ipairs(b.content) do table.insert(flat, x) end
      else
        table.insert(flat, b)
      end
    end
    for j, b in ipairs(flat) do
      if b.t == 'Para' then flat[j] = pandoc.Plain(b.content) end
    end
    l.content[i] = flat
  end
  return l
end

function OrderedList(l)
  return BulletList(l)
end

function Header(h)
  if h.level == 1 then return {} end
  h.level = h.level + 1
  h.attr = pandoc.Attr()
  return h
end

function Blocks(blocks)
  local out, code = {}, {}
  local function flush()
    if #code > 0 then
      table.insert(out, pandoc.RawBlock('markdown', '```\n' .. code_text(code) .. '\n```'))
      code = {}
    end
  end
  for _, b in ipairs(blocks) do
    local s = style(b)
    if s == 'code' then
      for _, x in ipairs(b.content) do table.insert(code, x) end
    else
      flush()
      if s and BOX[s] then
        table.insert(out, pandoc.RawBlock('markdown', '{{<' .. BOX[s] .. '>}}'))
        for _, x in ipairs(b.content) do table.insert(out, x) end
        table.insert(out, pandoc.RawBlock('markdown', '{{</note>}}'))
      elseif s then
        for _, x in ipairs(b.content) do table.insert(out, x) end
      else
        table.insert(out, b)
      end
    end
  end
  flush()
  return out
end
