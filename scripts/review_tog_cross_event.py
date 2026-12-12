"""Build two anonymized review packets and score completed independent submissions."""
import argparse
import hashlib
import json
from pathlib import Path
import random

from PIL import Image, ImageDraw

from analyze_tog_multi_player import pair_test, cluster

STATES = ("stable", "changed", "unclear")
MOUTHS = ("closed_or_narrow", "open", "unclear")
OUTCOMES = ("stable", "changed", "unclear")


def records(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def emit(path, rows):
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))


def framesheet(files, output):
    tile_width, tile_height = 142, 135
    columns = min(5, len(files))
    height = ((len(files) + columns - 1) // columns) * tile_height
    sheet = Image.new("L", (columns * tile_width, height), 12)
    draw = ImageDraw.Draw(sheet)
    for index, file in enumerate(files):
        with Image.open(file) as frame:
            frame = frame.convert("L")
            frame.thumbnail((tile_width - 8, tile_height - 22))
        x = (index % columns) * tile_width
        y = (index // columns) * tile_height
        sheet.paste(frame, (x + (tile_width-frame.width)//2, y + 17))
        draw.text((x+4, y+1), str(index+1), fill=233)
    sheet.save(output)


FORM = """<!doctype html>
<html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CS2 匿名动作标注</title>
<style>
:root{color-scheme:light}body{font:16px/1.5 system-ui;color:#172721;background:#f4f8f6;max-width:850px;margin:2rem auto;padding:0 1.2rem}
main{background:white;border:1px solid #d5e0dc;border-radius:12px;padding:1.25rem}
img{display:block;width:min(100%,710px);height:auto;margin:.8rem 0;border-radius:8px}button,select,input{font:inherit;margin:.15rem .3rem .15rem 0}
fieldset{border:0;padding:0}table{border-collapse:collapse}th,td{text-align:left;padding:.25rem .6rem;border-bottom:1px solid #e6eeea}
:focus-visible{outline:2px solid #008968}#done{font-weight:bold;margin-left:.7rem}label{display:inline-block}
</style>
<h1>CS2 匿名动作标注</h1>
<p>逐张比较头部与本序列第一张的姿态，并记录嘴唇开闭。能辨认的抬头、低头、转向或明显位移选择「偏离」。仅眨眼、亮度变化或压缩波动选择「无明显偏离」。耳麦覆盖唇线、模糊或画面外选择「不可判」。每条序列独立评判。最后单独判断两端点之间的可见变化。十帧图比较第 5、6 张，两帧图比较第 1、2 张。</p>
<p>请独立完成。如果中途换设备，可导出草稿，再选文件导入。提交前填写本研究中分配给你的评阅代号。</p>
<main><label>评阅代号 <input id="reviewer" autocomplete="off"></label> <span id="done"></span>
<div><button id="prev">上一条</button><button id="next">下一条</button><button id="pending">下一个未完成</button>
<label>序列 <select id="jump"></select></label></div>
<img id="sheet" alt="依时间排列的匿名帧">
<table><thead><tr><th>帧</th><th>头部相对第一张</th><th>唇部可见状态</th></tr></thead><tbody id="grid"></tbody></table>
<fieldset id="endpoints"><legend>两端点之间的明显变化</legend></fieldset>
<p><button id="download">导出 JSON</button><label>导入草稿 <input id="upload" type="file" accept=".json,application/json"></label></p>
</main>
<script>
const packet = __PACKET__;
const by = id => document.getElementById(id);
const labels = {
  head: [['','请选择'],['stable','无明显偏离'],['changed','偏离'],['unclear','不可判']],
  mouth: [['','请选择'],['closed_or_narrow','闭合或窄开'],['open','明显张开'],['unclear','不可判']]
};
const key = 'tog-review-'+packet.packet_id;
let draft;
try { draft = JSON.parse(localStorage.getItem(key)) || {}; } catch (_) { draft = {}; }
draft.rows ||= {};
let index = 0;
by('reviewer').value = draft.reviewer_id || '';
function persist() {
  draft.reviewer_id = by('reviewer').value.trim();
  try { localStorage.setItem(key,JSON.stringify(draft)); } catch (_) {}
  const count = packet.tasks.filter(item => complete(item)).length;
  by('done').textContent = count + ' / ' + packet.tasks.length + ' 已完成';
}
function complete(task) {
  const values = draft.rows[task.id];
  return values?.frames?.length === task.length
    && values.frames.every(frame => frame?.head && frame?.mouth)
    && Boolean(values.decision?.head && values.decision?.mouth);
}
function show() {
  const task = packet.tasks[index];
  by('jump').value = String(index);
  by('sheet').src = 'frames/' + task.id + '.png';
  by('grid').replaceChildren();
  draft.rows[task.id] ||= {frames:Array(task.length).fill(null), decision:{}};
  for (let frame=0; frame<task.length; frame++) {
    const row = by('grid').insertRow();
    row.insertCell().textContent = frame+1;
    for (const field of ['head','mouth']) {
      const fieldSelect = document.createElement('select');
      fieldSelect.setAttribute('aria-label', (frame+1) + ' ' + field);
      for (const [value,text] of labels[field]) fieldSelect.add(new Option(text,value));
      fieldSelect.value = draft.rows[task.id].frames[frame]?.[field] || '';
      fieldSelect.onchange = () => {
        draft.rows[task.id].frames[frame] ||= {};
        draft.rows[task.id].frames[frame][field] = fieldSelect.value;
        persist();
      };
      row.insertCell().append(fieldSelect);
    }
  }
  by('endpoints').querySelectorAll('label').forEach(label=>label.remove());
  for (const [field,text] of [['head','头部'], ['mouth','口部']]) {
    const label=document.createElement('label');
    label.textContent=text+' ';
    const choice=document.createElement('select');
    for (const [value,name] of [['','请选择'],['stable','无明显变化'],['changed','明显变化'],['unclear','不可判']])
      choice.add(new Option(name,value));
    choice.value=draft.rows[task.id].decision[field] || '';
    choice.onchange=() => { draft.rows[task.id].decision[field]=choice.value; persist(); };
    label.append(choice);
    by('endpoints').append(label);
  }
  by('prev').disabled = index === 0;
  by('next').disabled = index === packet.tasks.length-1;
  persist();
}
packet.tasks.forEach((task,i) => by('jump').add(new Option(task.id,String(i))));
by('jump').onchange = () => { index=Number(by('jump').value); show(); };
by('reviewer').onchange = persist;
by('prev').onclick = () => { if(index>0) index--; show(); };
by('next').onclick = () => { if(index+1<packet.tasks.length) index++; show(); };
by('pending').onclick = () => {
  for(let n=1;n<=packet.tasks.length;n++) {
    const candidate=(n+index)%packet.tasks.length;
    if(!complete(packet.tasks[candidate])) { index=candidate; show(); return; }
  }
};
by('download').onclick = () => {
  persist();
  const out = {packet_id:packet.packet_id, reviewer_id:draft.reviewer_id,
    responses:packet.tasks.map(task => ({id:task.id, ...(draft.rows[task.id] || {frames:[],decision:{}})}))};
  const link=document.createElement('a');
  link.href=URL.createObjectURL(new Blob([JSON.stringify(out,null,2)],{type:'application/json'}));
  link.download=packet.packet_id+'-responses.json';
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),1000);
};
by('upload').onchange = async () => {
  try {
    const value=JSON.parse(await by('upload').files[0].text());
    if(value.packet_id!==packet.packet_id) throw new Error();
    draft.rows=Object.fromEntries(value.responses.map(item=>[item.id,{frames:item.frames, decision:item.decision || {}}]));
    by('reviewer').value=value.reviewer_id || '';
    show();
  } catch (_) { alert('请选择此标注包导出的 JSON 文件。'); }
};
show();
</script></html>
"""


def build(experiment):
    private = experiment / "private"
    tasks = records(private / "review_tasks.jsonl")
    if not tasks:
        raise ValueError("No frozen review tasks")
    if len({item["task_id"] for item in tasks}) != len(tasks):
        raise ValueError("Duplicate review task")
    freeze = hashlib.sha256((private / "review_tasks.jsonl").read_bytes()).hexdigest()[:10]
    for reviewer in ("A", "B"):
        packet_id = f"{reviewer}-{freeze}"
        folder = private / f"reviewer_{reviewer}"
        key_path = private / f"key_{reviewer}.json"
        if key_path.exists():
            key = json.loads(key_path.read_text())
            if key["packet_id"] != packet_id or not (folder / "标注.html").is_file():
                raise ValueError(f"Existing packet {reviewer} does not match the frozen tasks")
            continue
        (folder / "frames").mkdir(parents=True, exist_ok=True)
        shuffled = list(tasks)
        random.SystemRandom().shuffle(shuffled)
        anonymous, mapping = [], []
        for number, task in enumerate(shuffled, start=1):
            blind_id = f"{reviewer}{number:04d}"
            files = [private / name for name in task["images"]]
            output = folder / "frames" / f"{blind_id}.png"
            framesheet(files, output)
            mapping.append({
                "id": blind_id, "task_id": task["task_id"], "length": len(files),
                "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
            })
            anonymous.append({"id": blind_id, "length": len(files)})
        payload = json.dumps({"packet_id": packet_id, "tasks": anonymous})
        (folder / "标注.html").write_text(FORM.replace("__PACKET__", payload))
        key_path.write_text(json.dumps({
            "packet_id": packet_id, "mapping": mapping,
        }, indent=2)+"\n")
    print(f"{len(tasks)} tasks in each anonymized packet")


def decoded(experiment, reviewer, path):
    key_path = experiment / "private" / f"key_{reviewer}.json"
    key = json.loads(key_path.read_text())
    result = json.loads(path.read_text())
    if result["packet_id"] != key["packet_id"] or not result["reviewer_id"].strip():
        raise ValueError(f"Incorrect packet ID or missing reviewer ID in {path}")
    values = {row["id"]: row for row in result["responses"]}
    if len(values) != len(result["responses"]) or set(values) != {item["id"] for item in key["mapping"]}:
        raise ValueError(f"Incomplete or duplicated review IDs in {path}")
    joined = {}
    for item in key["mapping"]:
        review_id = item["id"]
        img = experiment / "private" / f"reviewer_{reviewer}" / "frames" / f"{review_id}.png"
        if hashlib.sha256(img.read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError(f"Packet image hash mismatch for {review_id}")
        record = values[review_id]
        frames = record["frames"]
        if len(frames) != item["length"] or any(
            not frame or frame["head"] not in STATES or frame["mouth"] not in MOUTHS for frame in frames
        ):
            raise ValueError(f"Incomplete or invalid rating for {review_id}")
        decision = record["decision"]
        if set(decision) != {"head","mouth"} or any(v not in OUTCOMES for v in decision.values()):
            raise ValueError(f"Incomplete endpoint comparison for {review_id}")
        endpoints = frames[4:6] if len(frames) == 10 else frames
        for measure in ("head", "mouth"):
            if any(frame[measure] == "unclear" for frame in endpoints) and decision[measure] != "unclear":
                raise ValueError(f"Unclear endpoint must be encoded as unclear in {review_id}")
        joined[item["task_id"]] = record
    return result["reviewer_id"].strip(), joined


def agreement(pairs):
    matrix = [[0]*3 for _ in range(3)]
    for left, right in pairs:
        matrix[OUTCOMES.index(left)][OUTCOMES.index(right)] += 1
    n = len(pairs)
    if not n:
        return None
    marg_left = [sum(row) for row in matrix]
    marg_right = [sum(row[i] for row in matrix) for i in range(3)]
    observed = sum(matrix[i][i] for i in range(3))/n
    expected = sum(a*b for a,b in zip(marg_left, marg_right))/n**2
    means = [2*matrix[i][i]/(marg_left[i]+marg_right[i]) if marg_left[i]+marg_right[i] else None for i in range(2)]
    return dict(n=n,labels=OUTCOMES,matrix=matrix,agreement=observed,
                kappa=(observed-expected)/(1-expected) if expected<1 else None,
                negative_agreement=means[0],positive_agreement=means[1])


def concordant(values):
    if values[0] != values[1] or values[0] == "unclear":
        return None
    return int(values[0] == "changed")


def delayed_stats(rows, sequences, allow):
    delayed = {(r["sequence_id"], r["window_s"], r["mode"]): r for r in rows if r["mode"] != "nearest"}
    results = {}
    for window in sorted({key[1] for key in delayed}):
        comparisons = []
        for sequence_id, sequence in sequences.items():
            event = delayed.get((sequence_id, window, "event"))
            control = delayed.get((sequence_id, window, "control"))
            if allow(sequence) and event and control:
                comparisons.append((sequence, event, control))
        effects = {"captured_pairs": len(comparisons)}
        for measure in ("head", "mouth"):
            eligible = []
            for sequence, event, control in comparisons:
                event_code = concordant(event["outcomes"][measure])
                control_code = concordant(control["outcomes"][measure])
                if event_code is not None and control_code is not None:
                    eligible.append((event_code, control_code, sequence))
            effects[measure] = pair_test(eligible)
            effects[measure]["by_series"] = cluster([
                (s["match_id"], f'{s["map_uid"]}/{s["real_round"]}', e-c) for e,c,s in eligible
            ])
        results[str(window)] = effects
    return results


def score(experiment, file_a, file_b, output):
    id_a, a = decoded(experiment, "A", file_a)
    id_b, b = decoded(experiment, "B", file_b)
    if id_a.casefold() == id_b.casefold():
        raise ValueError("Each reviewer must have a distinct study ID")
    task_data = records(experiment / "private" / "review_tasks.jsonl")
    if set(a) != set(b) or set(a) != {row["task_id"] for row in task_data}:
        raise ValueError("Both packets must cover the same tasks")
    rows = []
    for row in task_data:
        task_id = row["task_id"]
        rec_a, rec_b = a[task_id], b[task_id]
        frames_a, frames_b = rec_a["frames"], rec_b["frames"]
        endpoints = {measure: [record["decision"][measure] for record in (rec_a,rec_b)]
                     for measure in ("head", "mouth")}
        rows.append(dict(task_id=task_id, sequence_id=row["sequence_id"], mode=row["kind"],
                         window_s=row["window_s"], outcomes=endpoints,
                         all_readable={measure:all(frame[measure]!="unclear" for frame in (*frames_a,*frames_b))
                                       for measure in ("head","mouth")}))
    summary = {}
    for kind in sorted({row["mode"] for row in rows}):
        rr = [row for row in rows if row["mode"] == kind]
        summary[kind] = {measure:agreement([row["outcomes"][measure] for row in rr])
                         for measure in ("head","mouth")}
    paired = []
    nearest = {r["sequence_id"]:r for r in rows if r["mode"]=="nearest"}
    sequences = {s["sequence_id"]:s for s in records(experiment / "sequences.jsonl")}
    for pair in records(experiment / "observed_pairs.jsonl"):
        left = nearest[pair["loss_sequence"]]
        right = nearest[pair["win_sequence"]]
        clear = {measure:left["all_readable"][measure] and right["all_readable"][measure] for measure in ("head","mouth")}
        paired.append(dict(**pair,head_both_clear=clear["head"],head_mouth_both_clear=all(clear.values()),
                           loss=left["outcomes"],win=right["outcomes"]))
    paired_stats = {}
    for measure in ("head","mouth"):
        eligible = []
        for case in paired:
            fields = case["head_both_clear"] if measure=="head" else case["head_mouth_both_clear"]
            l = concordant(case["loss"][measure])
            w = concordant(case["win"][measure])
            if fields and l is not None and w is not None:
                eligible.append((l,w,case))
        paired_stats[measure]=pair_test(eligible)
        paired_stats[measure]["by_series"]=cluster([
            (case["match_id"],case["loss_key"],l-w) for l,w,case in eligible
        ])
    emit(output.with_suffix(".rows.jsonl"), rows)
    output.write_text(json.dumps({
        "completed_review_packets": 2, "paired": paired, "agreement": summary,
        "paired_stats": paired_stats,
        "delayed_score_anchor": delayed_stats(rows, sequences, lambda s: s["anchor_kind"] == "score"),
        "delayed_score_anchor_new": delayed_stats(
            rows, sequences, lambda s: s["anchor_kind"] == "score" and not s["prior_observation"]
        ),
    }, indent=2)+"\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cli = parser.add_subparsers(dest="action",required=True)
    b = cli.add_parser("build")
    b.add_argument("experiment",type=Path)
    s = cli.add_parser("score")
    s.add_argument("experiment",type=Path)
    s.add_argument("review_a",type=Path)
    s.add_argument("review_b",type=Path)
    s.add_argument("--out",type=Path,required=True)
    args = parser.parse_args()
    if args.action=="build":
        build(args.experiment)
    else:
        score(args.experiment,args.review_a,args.review_b,args.out)


if __name__=="__main__":
    main()
