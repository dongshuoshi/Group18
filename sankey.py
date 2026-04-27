import pandas as pd
import plotly.graph_objects as go
from collections import defaultdict

input_path = "平台路径.xlsx"
output_html = "cross_platform_sankey.html"

df = pd.read_excel(input_path, sheet_name="3_多平台链条明细")
df = df.dropna(how="all")

df["引流平台"] = df["引流平台"].fillna("未知引流平台").astype(str)
df["中转平台"] = df["中转平台"].fillna("无中转/直接转化").astype(str)
df["转化平台"] = df["转化平台"].fillna("未知转化平台").astype(str)

total = len(df)

edge_counts = defaultdict(int)

for _, row in df.iterrows():
    lead = "Lead generation｜" + row["引流平台"]
    transfer = "Transfer｜" + row["中转平台"]
    conversion = "Conversion｜" + row["转化平台"]

    edge_counts[(lead, transfer)] += 1
    edge_counts[(transfer, conversion)] += 1

labels_order = []

for stage in ["Lead generation｜", "Transfer｜", "Conversion｜"]:
    stage_nodes = set()

    for source, target in edge_counts:
        if source.startswith(stage):
            stage_nodes.add(source)
        if target.startswith(stage):
            stage_nodes.add(target)

    stage_nodes = sorted(
        stage_nodes,
        key=lambda x: (
            -sum(v for (s, t), v in edge_counts.items() if s == x or t == x),
            x
        )
    )

    labels_order.extend(stage_nodes)

label_to_id = {label: idx for idx, label in enumerate(labels_order)}

sources = []
targets = []
values = []
link_labels = []

for (source, target), value in sorted(edge_counts.items(), key=lambda x: -x[1]):
    sources.append(label_to_id[source])
    targets.append(label_to_id[target])
    values.append(value)

    link_labels.append(
        f"{source.replace('｜', ': ')} → "
        f"{target.replace('｜', ': ')}: "
        f"{value} cases, {value / total * 100:.2f}%"
    )

display_labels = []

for label in labels_order:
    stage, platform = label.split("｜", 1)
    display_labels.append(f"{stage}<br>{platform}")

node_colors = []

for label in labels_order:
    if label.startswith("Lead generation｜"):
        node_colors.append("rgba(84, 130, 255, 0.85)")
    elif label.startswith("Transfer｜"):
        node_colors.append("rgba(255, 170, 70, 0.85)")
    else:
        node_colors.append("rgba(73, 190, 138, 0.85)")

link_colors = []

for source_id in sources:
    source_label = labels_order[source_id]

    if source_label.startswith("Lead generation｜"):
        link_colors.append("rgba(84, 130, 255, 0.22)")
    elif source_label.startswith("Transfer｜"):
        link_colors.append("rgba(255, 170, 70, 0.24)")
    else:
        link_colors.append("rgba(73, 190, 138, 0.22)")

fig = go.Figure(
    data=[
        go.Sankey(
            arrangement="snap",
            node=dict(
                pad=22,
                thickness=20,
                line=dict(
                    color="rgba(60, 60, 60, 0.35)",
                    width=0.5
                ),
                label=display_labels,
                color=node_colors,
                hovertemplate="%{label}<br>Flow: %{value} cases<extra></extra>"
            ),
            link=dict(
                source=sources,
                target=targets,
                value=values,
                label=link_labels,
                color=link_colors,
                hovertemplate="%{label}<extra></extra>"
            )
        )
    ]
)

fig.update_layout(
    title={
        "text": f"Cross-Platform Scam Sankey Diagram: Lead Generation → Transfer → Conversion (n={total:,})",
        "x": 0.5,
        "xanchor": "center",
        "font": {"size": 22}
    },
    font=dict(
        size=13,
        family="Microsoft YaHei, SimHei, Arial"
    ),
    width=1400,
    height=850,
    margin=dict(
        l=30,
        r=30,
        t=90,
        b=70
    ),
    annotations=[
        dict(
            text="Data source: 3_多平台链条明细. Link width represents the frequency of platform transitions.",
            x=0.5,
            y=-0.06,
            xref="paper",
            yref="paper",
            showarrow=False,
            font=dict(size=12, color="gray")
        )
    ]
)

fig.write_html(output_html, include_plotlyjs="cdn", full_html=True)

print("Sankey diagram saved to:", output_html)
print("Total records:", total)

print("Top platform transitions:")
for (source, target), value in sorted(edge_counts.items(), key=lambda x: -x[1])[:10]:
    print(
        source,
        "→",
        target,
        value,
        f"{value / total * 100:.2f}%"
    )
