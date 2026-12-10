#!/usr/bin/env python3
"""
Generator and strict XML/geometry validator for the 5-Stage Cross-Cloud FinOps
Pipeline & Consolidation Draw.io diagram series.

Zero third-party dependencies (Python 3 stdlib only).
Usage:
    python3 build_diagrams.py            # Generate all 5 stage files + combined deck
    python3 build_diagrams.py --validate # Generate and run strict structural & geometry checks
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DIAGRAMS_DIR = os.path.dirname(SCRIPT_DIR)
ICONS_CACHE_PATH = os.path.join(SCRIPT_DIR, "icons_cache.json")

FONT_FAMILY = "Inter,Helvetica,Arial"


def load_icons() -> Dict[str, str]:
    with open(ICONS_CACHE_PATH, "r", encoding="utf-8") as f:
        raw = json.load(f)
    encoded: Dict[str, str] = {}
    for key, svg in raw.items():
        # URL-encode SVGs so semicolons never collide with Draw.io style delimiters
        encoded[key] = "data:image/svg+xml," + urllib.parse.quote(svg, safe="")
    return encoded


ICONS = load_icons()


# Palette tokens
PALETTE = {
    "banner_bg": "#0F172A",
    "banner_stroke": "#1E293B",
    "aws_fill": "#FFF7ED",
    "aws_stroke": "#EA580C",
    "gcp_fill": "#EFF6FF",
    "gcp_stroke": "#2563EB",
    "k8s_fill": "#EEF2FF",
    "k8s_stroke": "#4F46E5",
    "saas_fill": "#F5F3FF",
    "saas_stroke": "#7C3AED",
    "focus_fill": "#ECFDF5",
    "focus_stroke": "#059669",
    "warn_fill": "#FEF3C7",
    "warn_stroke": "#D97706",
    "danger_fill": "#FEF2F2",
    "danger_stroke": "#DC2626",
    "slate_fill": "#F8FAFC",
    "slate_stroke": "#475569",
    "info_fill": "#F0F9FF",
    "info_stroke": "#0284C7",
    "edge_billing": "#334155",
    "edge_telemetry": "#2563EB",
    "edge_alert": "#D97706",
    "edge_auto": "#059669",
    "edge_danger": "#DC2626",
}


@dataclass
class Cell:
    id: str
    value: str
    style: str
    x: float = 0
    y: float = 0
    w: float = 0
    h: float = 0
    parent: str = "1"
    vertex: bool = True
    edge: bool = False
    source: Optional[str] = None
    target: Optional[str] = None
    waypoints: List[Tuple[float, float]] = field(default_factory=list)


class DiagramBuilder:
    """Declarative builder for a single Draw.io <diagram> page."""

    def __init__(self, stage_num: int, diagram_id: str, tab_name: str, width: int, height: int):
        self.stage_num = stage_num
        self.prefix = f"s{stage_num}_"
        self.diagram_id = diagram_id
        self.tab_name = tab_name
        self.width = width
        self.height = height
        self.cells: List[Cell] = []
        self._id_counter = 10

    def _uid(self, suffix: Optional[str] = None) -> str:
        if suffix:
            return f"{self.prefix}{suffix}"
        self._id_counter += 1
        return f"{self.prefix}n{self._id_counter}"

    def add_banner(
        self,
        title: str,
        subtitle: str,
        phase_badge: str,
        phase_color: str,
        metrics: List[Tuple[str, str]],
    ) -> str:
        """Full-width dark slate title banner with stage pill, phase badge, and scale telemetry strip."""
        bx, by, bw, bh = 20, 20, self.width - 40, 86
        banner_id = self._uid("banner")
        banner_style = (
            f"rounded=1;arcSize=10;whiteSpace=wrap;html=1;container=1;collapsible=0;"
            f"recursiveResize=0;fillColor={PALETTE['banner_bg']};strokeColor={PALETTE['banner_stroke']};"
            f"strokeWidth=1.5;fontFamily={FONT_FAMILY};"
        )
        self.cells.append(Cell(id=banner_id, value="", style=banner_style, x=bx, y=by, w=bw, h=bh, parent="1"))

        # Stage badge pill (left)
        pill_id = self._uid("stage_pill")
        pill_style = (
            f"rounded=1;arcSize=50;whiteSpace=wrap;html=1;fillColor=#1E293B;strokeColor=#38BDF8;"
            f"strokeWidth=1.5;fontColor=#38BDF8;fontStyle=1;fontSize=11;align=center;verticalAlign=middle;"
            f"fontFamily={FONT_FAMILY};"
        )
        self.cells.append(
            Cell(id=pill_id, value=f"STAGE {self.stage_num} OF 5", style=pill_style, x=16, y=14, w=116, h=26, parent=banner_id)
        )

        # Title + subtitle
        title_id = self._uid("banner_title")
        title_html = (
            f"<div style='text-align:left;'>"
            f"<b style='font-size:16px;color:#F8FAFC;'>{title}</b>"
            f"<br/><span style='font-size:11px;color:#CBD5E1;'>{subtitle}</span>"
            f"</div>"
        )
        title_style = (
            f"text;html=1;whiteSpace=wrap;align=left;verticalAlign=middle;fillColor=none;strokeColor=none;"
            f"fontFamily={FONT_FAMILY};"
        )
        self.cells.append(
            Cell(id=title_id, value=title_html, style=title_style, x=144, y=8, w=bw - 390, h=42, parent=banner_id)
        )

        # Phase / Maturity badge (top right)
        phase_id = self._uid("phase_pill")
        phase_style = (
            f"rounded=1;arcSize=50;whiteSpace=wrap;html=1;fillColor={phase_color};strokeColor=none;"
            f"fontColor=#FFFFFF;fontStyle=1;fontSize=11;align=center;verticalAlign=middle;fontFamily={FONT_FAMILY};"
        )
        self.cells.append(
            Cell(id=phase_id, value=phase_badge, style=phase_style, x=bw - 232, y=14, w=216, h=26, parent=banner_id)
        )

        # Scale Telemetry Strip (bottom half of banner)
        strip_html = " &nbsp;&nbsp;|&nbsp;&nbsp; ".join(
            f"<span style='color:#94A3B8;'>{k}:</span> <b style='color:#F8FAFC;'>{v}</b>"
            for k, v in metrics
        )
        strip_id = self._uid("scale_strip")
        strip_style = (
            f"rounded=1;arcSize=20;whiteSpace=wrap;html=1;fillColor=#1E293B;strokeColor=#334155;"
            f"fontSize=10.5;align=center;verticalAlign=middle;fontFamily={FONT_FAMILY};"
        )
        self.cells.append(
            Cell(id=strip_id, value=strip_html, style=strip_style, x=16, y=52, w=bw - 32, h=26, parent=banner_id)
        )
        return banner_id

    def add_column_header(self, x: float, y: float, w: float, text: str) -> str:
        cid = self._uid()
        style = (
            f"rounded=1;arcSize=25;whiteSpace=wrap;html=1;fillColor=#E2E8F0;strokeColor=#CBD5E1;"
            f"fontColor=#1E293B;fontStyle=1;fontSize=11;align=center;verticalAlign=middle;fontFamily={FONT_FAMILY};"
        )
        self.cells.append(Cell(id=cid, value=text, style=style, x=x, y=y, w=w, h=28, parent="1"))
        return cid

    def add_zone(
        self,
        zone_key: str,
        title: str,
        x: float,
        y: float,
        w: float,
        h: float,
        fill_color: str,
        stroke_color: str,
        dashed: bool = False,
        title_color: str = "#0F172A",
    ) -> str:
        zid = self._uid(zone_key)
        dash_str = "dashed=1;dashPattern=6 4;" if dashed else "dashed=0;"
        style = (
            f"rounded=1;arcSize=6;whiteSpace=wrap;html=1;container=1;collapsible=0;recursiveResize=0;"
            f"verticalAlign=top;align=left;spacingTop=8;spacingLeft=12;spacingRight=10;"
            f"fontStyle=1;fontSize=12;fontColor={title_color};fillColor={fill_color};"
            f"strokeColor={stroke_color};strokeWidth=1.8;{dash_str}fontFamily={FONT_FAMILY};"
        )
        self.cells.append(Cell(id=zid, value=title, style=style, x=x, y=y, w=w, h=h, parent="1"))
        return zid

    def add_card(
        self,
        card_key: str,
        title: str,
        detail: str,
        x: float,
        y: float,
        w: float,
        h: float,
        parent: str,
        icon_key: str,
        border_color: str = "#CBD5E1",
        fill_color: str = "#FFFFFF",
        swap_out: Optional[str] = None,
        badge: Optional[str] = None,
    ) -> str:
        cid = self._uid(card_key)
        icon_uri = ICONS[icon_key]
        parts = [f"<b style='font-size:11px;color:#0F172A;'>{title}</b>"]
        if badge:
            parts.append(f" <span style='font-size:9px;color:{border_color};font-weight:bold;'>[{badge}]</span>")
        parts.append(f"<br/><span style='font-size:9.5px;color:#475569;'>{detail}</span>")
        if swap_out:
            parts.append(f"<br/><span style='font-size:9px;color:#64748B;'><i>Swap-out: {swap_out}</i></span>")
        label_html = "".join(parts)

        style = (
            f"shape=label;rounded=1;arcSize=12;whiteSpace=wrap;html=1;"
            f"fillColor={fill_color};strokeColor={border_color};strokeWidth=1.5;"
            f"image={icon_uri};imageAlign=left;imageVerticalAlign=middle;imageWidth=28;imageHeight=28;"
            f"imageAspect=1;spacingLeft=42;spacingRight=8;spacingTop=4;spacingBottom=4;"
            f"align=left;verticalAlign=middle;fontFamily={FONT_FAMILY};"
        )
        self.cells.append(Cell(id=cid, value=label_html, style=style, x=x, y=y, w=w, h=h, parent=parent))
        return cid

    def add_note_box(
        self,
        note_key: str,
        title: str,
        body: str,
        x: float,
        y: float,
        w: float,
        h: float,
        parent: str,
        fill_color: str,
        stroke_color: str,
        title_color: str = "#0F172A",
    ) -> str:
        nid = self._uid(note_key)
        html = (
            f"<div style='text-align:left;'>"
            f"<b style='font-size:10.5px;color:{title_color};'>{title}</b>"
            f"<br/><span style='font-size:9.5px;color:#334155;'>{body}</span>"
            f"</div>"
        )
        style = (
            f"rounded=1;arcSize=10;whiteSpace=wrap;html=1;fillColor={fill_color};"
            f"strokeColor={stroke_color};strokeWidth=1.3;dashed=1;dashPattern=4 3;"
            f"align=left;verticalAlign=middle;spacingLeft=10;spacingRight=10;spacingTop=4;spacingBottom=4;"
            f"fontFamily={FONT_FAMILY};"
        )
        self.cells.append(Cell(id=nid, value=html, style=style, x=x, y=y, w=w, h=h, parent=parent))
        return nid

    def add_legend(self, y: float) -> str:
        """Full-width compact horizontal legend bar placed cleanly above the footer."""
        lx, lw, lh = 20, self.width - 40, 42
        leg_id = self._uid("legend")
        leg_style = (
            f"rounded=1;arcSize=14;whiteSpace=wrap;html=1;container=1;collapsible=0;recursiveResize=0;"
            f"fillColor=#F8FAFC;strokeColor=#CBD5E1;strokeWidth=1.2;fontFamily={FONT_FAMILY};"
        )
        self.cells.append(Cell(id=leg_id, value="", style=leg_style, x=lx, y=y, w=lw, h=lh, parent="1"))

        title_id = self._uid("legend_title")
        self.cells.append(
            Cell(
                id=title_id,
                value="<b>ARROW LEGEND:</b>",
                style=f"text;html=1;align=left;verticalAlign=middle;fillColor=none;strokeColor=none;fontSize=10;fontColor=#475569;fontFamily={FONT_FAMILY};",
                x=14,
                y=8,
                w=110,
                h=26,
                parent=leg_id,
            )
        )

        items = [
            ("Billing / Cost Data Flow", PALETTE["edge_billing"], False),
            ("Telemetry / K8s / CMDB Enrichment", PALETTE["edge_telemetry"], True),
            ("Alerts / Anomalies / Showback", PALETTE["edge_alert"], False),
            ("Automated Governance / Commitments / ERP", PALETTE["edge_auto"], False),
        ]
        item_w = (lw - 140) / len(items)
        for idx, (label, color, is_dashed) in enumerate(items):
            ix = 128 + idx * item_w
            # Swatch line pill + text
            dash_css = "border-bottom: 2.5px dashed " + color if is_dashed else "border-bottom: 2.5px solid " + color
            swatch_html = (
                f"<span style='display:inline-block;width:26px;height:6px;{dash_css};vertical-align:middle;margin-right:6px;'></span>"
                f"<span style='font-size:10px;color:#1E293B;font-weight:600;'>&#9654; {label}</span>"
            )
            item_id = self._uid(f"leg_{idx}")
            self.cells.append(
                Cell(
                    id=item_id,
                    value=swatch_html,
                    style=f"text;html=1;whiteSpace=wrap;align=left;verticalAlign=middle;fillColor=none;strokeColor=none;fontFamily={FONT_FAMILY};",
                    x=ix,
                    y=8,
                    w=item_w - 8,
                    h=26,
                    parent=leg_id,
                )
            )
        return leg_id

    def add_footer(self, y: float, title: str, body: str, is_run_state: bool = False) -> str:
        fx, fw, fh = 20, self.width - 40, 66
        fid = self._uid("footer")
        fill = "#ECFDF5" if is_run_state else "#FFFBEB"
        stroke = "#059669" if is_run_state else "#D97706"
        tcolor = "#065F46" if is_run_state else "#92400E"
        html = (
            f"<div style='text-align:left;'>"
            f"<b style='font-size:11.5px;color:{tcolor};'>{title}</b>"
            f"<br/><span style='font-size:10.5px;color:#1E293B;'>{body}</span>"
            f"</div>"
        )
        style = (
            f"rounded=1;arcSize=10;whiteSpace=wrap;html=1;fillColor={fill};"
            f"strokeColor={stroke};strokeWidth=1.8;align=left;verticalAlign=middle;"
            f"spacingLeft=16;spacingRight=16;fontFamily={FONT_FAMILY};"
        )
        self.cells.append(Cell(id=fid, value=html, style=style, x=fx, y=y, w=fw, h=fh, parent="1"))
        return fid

    def add_edge(
        self,
        source: str,
        target: str,
        label: str = "",
        color: str = PALETTE["edge_billing"],
        dashed: bool = False,
        exit_pt: Tuple[float, float] = (1.0, 0.5),
        entry_pt: Tuple[float, float] = (0.0, 0.5),
        waypoints: Optional[List[Tuple[float, float]]] = None,
        stroke_width: float = 1.8,
    ) -> str:
        eid = self._uid()
        dash_str = "dashed=1;dashPattern=6 4;" if dashed else "dashed=0;"
        style = (
            f"edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;"
            f"strokeColor={color};strokeWidth={stroke_width};{dash_str}"
            f"endArrow=block;endFill=1;exitX={exit_pt[0]};exitY={exit_pt[1]};exitDx=0;exitDy=0;"
            f"entryX={entry_pt[0]};entryY={entry_pt[1]};entryDx=0;entryDy=0;"
            f"fontFamily={FONT_FAMILY};fontSize=9.5;fontColor={color};fontStyle=1;"
            f"labelBackgroundColor=#FFFFFF;labelBorderColor=none;"
        )
        self.cells.append(
            Cell(
                id=eid,
                value=label,
                style=style,
                parent="1",
                vertex=False,
                edge=True,
                source=source,
                target=target,
                waypoints=waypoints or [],
            )
        )
        return eid

    def to_diagram_element(self) -> ET.Element:
        diagram = ET.Element("diagram", {"id": self.diagram_id, "name": self.tab_name})
        model = ET.SubElement(
            diagram,
            "mxGraphModel",
            {
                "dx": "1426",
                "dy": "798",
                "grid": "1",
                "gridSize": "10",
                "guides": "1",
                "tooltips": "1",
                "connect": "1",
                "arrows": "1",
                "fold": "1",
                "page": "1",
                "pageScale": "1",
                "pageWidth": str(self.width),
                "pageHeight": str(self.height),
                "background": "#FFFFFF",
            },
        )
        root = ET.SubElement(model, "root")
        ET.SubElement(root, "mxCell", {"id": "0"})
        ET.SubElement(root, "mxCell", {"id": "1", "parent": "0"})

        for cell in self.cells:
            attrs = {
                "id": cell.id,
                "value": cell.value,
                "style": cell.style,
                "parent": cell.parent,
            }
            if cell.vertex:
                attrs["vertex"] = "1"
                el = ET.SubElement(root, "mxCell", attrs)
                ET.SubElement(
                    el,
                    "mxGeometry",
                    {
                        "x": str(round(cell.x, 1)),
                        "y": str(round(cell.y, 1)),
                        "width": str(round(cell.w, 1)),
                        "height": str(round(cell.h, 1)),
                        "as": "geometry",
                    },
                )
            else:
                attrs["edge"] = "1"
                if cell.source:
                    attrs["source"] = cell.source
                if cell.target:
                    attrs["target"] = cell.target
                el = ET.SubElement(root, "mxCell", attrs)
                geom = ET.SubElement(el, "mxGeometry", {"relative": "1", "as": "geometry"})
                if cell.waypoints:
                    arr = ET.SubElement(geom, "Array", {"as": "points"})
                    for wx, wy in cell.waypoints:
                        ET.SubElement(arr, "mxPoint", {"x": str(round(wx, 1)), "y": str(round(wy, 1))})
        return diagram


# ---------------------------------------------------------------------------
# Stage 1: Single-Cloud Native (Crawl)
# ---------------------------------------------------------------------------
def build_stage_1() -> DiagramBuilder:
    b = DiagramBuilder(1, "stage-1", "1. Single-Cloud Native", 1480, 840)
    b.add_banner(
        title="Single-Cloud Native & Siloed Billing",
        subtitle="Disconnected cloud consoles + manual CSV spreadsheets at month-end",
        phase_badge="INFORM · CRAWL",
        phase_color="#D97706",
        metrics=[
            ("Footprint", "1–10 Accounts / Projects"),
            ("Monthly Spend", "&lt; $50K / mo"),
            ("Data Latency", "24–48h"),
            ("Allocated", "~50–65%"),
            ("Forecast Variance", "±20%"),
        ],
    )

    cols = [(20, 260), (320, 250), (610, 260), (910, 260), (1210, 250)]
    headers = [
        "1. SILOED CLOUD FOOTPRINTS",
        "2. NATIVE CONSOLES",
        "3. MANUAL CONSOLIDATION",
        "4. VISIBILITY GAPS",
        "5. REACTIVE PERSONAS",
    ]
    for (cx, cw), htext in zip(cols, headers):
        b.add_column_header(cx, 122, cw, htext)

    # Col 1: AWS Lane (top) & GCP Lane (bottom)
    z_aws = b.add_zone("z_aws", "AWS Accounts (Standalone)", 20, 162, 260, 244, PALETTE["aws_fill"], PALETTE["aws_stroke"])
    c_aws_res = b.add_card(
        "aws_res",
        "EC2, EBS, S3, RDS",
        "Basic manual resource tags (Team, Env)",
        16, 46, 228, 78, z_aws, "logos:aws-ec2", PALETTE["aws_stroke"]
    )
    b.add_note_box(
        "aws_lag",
        "AWS Cost Allocation Tag Lag",
        "Tags take up to 24h to activate & are NOT retroactive on historical spend.",
        16, 144, 228, 82, z_aws, "#FFEDD5", PALETTE["aws_stroke"], "#9A3412"
    )

    z_gcp = b.add_zone("z_gcp", "GCP Projects (Standalone)", 20, 428, 260, 244, PALETTE["gcp_fill"], PALETTE["gcp_stroke"])
    c_gcp_res = b.add_card(
        "gcp_res",
        "GCE, GCS, Cloud SQL",
        "GCP Labels + Project hierarchy boundaries",
        16, 46, 228, 78, z_gcp, "gcp:cloud-sql", PALETTE["gcp_stroke"]
    )
    b.add_note_box(
        "gcp_note",
        "Native Project Boundary",
        "Projects isolate workloads naturally, but billing stays trapped inside GCP.",
        16, 144, 228, 82, z_gcp, "#DBEAFE", PALETTE["gcp_stroke"], "#1E40AF"
    )

    # Col 2: Native Consoles (intentionally separated lanes)
    z_c_aws = b.add_zone("z_c_aws", "AWS Billing Lane", 320, 162, 250, 244, PALETTE["aws_fill"], PALETTE["aws_stroke"])
    c_aws_ce = b.add_card(
        "aws_ce",
        "AWS Cost Explorer & Budgets",
        "Account-scoped views, email threshold alerts",
        16, 54, 218, 84, z_c_aws, "logos:aws", PALETTE["aws_stroke"]
    )
    b.add_note_box(
        "ce_limit",
        "AWS-Only Lens",
        "Unblended vs. Amortized toggle; blind to GCP workloads.",
        16, 156, 218, 70, z_c_aws, "#FFFFFF", PALETTE["aws_stroke"], "#9A3412"
    )

    z_c_gcp = b.add_zone("z_c_gcp", "GCP Billing Lane", 320, 428, 250, 244, PALETTE["gcp_fill"], PALETTE["gcp_stroke"])
    c_gcp_con = b.add_card(
        "gcp_con",
        "GCP Cloud Billing Console",
        "Billing reports, CUD overview, budget alerts",
        16, 54, 218, 84, z_c_gcp, "gcp:billing", PALETTE["gcp_stroke"]
    )
    b.add_note_box(
        "gcp_limit",
        "GCP-Only Lens",
        "Different SKU naming & credit rules vs. AWS.",
        16, 156, 218, 70, z_c_gcp, "#FFFFFF", PALETTE["gcp_stroke"], "#1E40AF"
    )

    # Col 3: Manual CSV Consolidation
    z_man = b.add_zone("z_man", "Manual Aggregation Bottleneck", 610, 162, 260, 510, PALETTE["danger_fill"], PALETTE["danger_stroke"], dashed=True)
    c_csv = b.add_card(
        "csv_exp",
        "Ad-Hoc CSV Downloads",
        "Manual monthly exports from 2 separate consoles",
        16, 56, 228, 88, z_man, "tag-gate", PALETTE["danger_stroke"]
    )
    c_sheet = b.add_card(
        "sheet",
        "Excel / Google Sheets",
        "VLOOKUPs, manual FX & pivot tables at month-end",
        16, 184, 228, 92, z_man, "spreadsheet", PALETTE["danger_stroke"], badge="MANUAL"
    )
    b.add_note_box(
        "man_lag",
        "No Canonical Schema",
        "AWS LineItem/UsageAmount != GCP SKU/Cost. Every team builds custom spreadsheets.",
        16, 316, 228, 120, z_man, "#FFFFFF", PALETTE["danger_stroke"], "#991B1B"
    )

    # Col 4: Pain Points
    z_pain = b.add_zone("z_pain", "Why Decisions Stall", 910, 162, 260, 510, PALETTE["warn_fill"], PALETTE["warn_stroke"])
    c_gap1 = b.add_card(
        "gap1",
        "Cash vs. Unblended Confusion",
        "Upfront RI/SP spikes distort monthly product costs",
        16, 56, 228, 88, z_pain, "amortization", PALETTE["warn_stroke"]
    )
    c_gap2 = b.add_card(
        "gap2",
        "Zero Shared-Cost Split",
        "Shared VPC, NAT, K8s & logging stay unallocated",
        16, 184, 228, 88, z_pain, "anomaly", PALETTE["warn_stroke"]
    )
    c_gap3 = b.add_card(
        "gap3",
        "Month-End Invoice Surprises",
        "Runaway jobs discovered 30 days after spend occurred",
        16, 312, 228, 88, z_pain, "unit-econ", PALETTE["warn_stroke"]
    )

    # Col 5: Personas
    z_per = b.add_zone("z_per", "Siloed Personas", 1210, 162, 250, 510, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_fin = b.add_card(
        "fin",
        "Finance / Accounting",
        "Reconciles PDF invoices manually at month-end",
        16, 86, 218, 96, z_per, "persona-fin", PALETTE["slate_stroke"]
    )
    c_eng = b.add_card(
        "eng",
        "Solo Cloud / DevOps Eng",
        "Reactive console checks when Finance pings",
        16, 240, 218, 96, z_per, "persona-eng", PALETTE["slate_stroke"]
    )
    b.add_note_box(
        "no_finops",
        "No Dedicated FinOps Loop",
        "Engineers lack unit cost context; Finance lacks resource ownership.",
        16, 386, 218, 96, z_per, "#FFFFFF", PALETTE["slate_stroke"]
    )

    # Edges
    b.add_edge(c_aws_res, c_aws_ce, "AWS Usage", PALETTE["edge_billing"])
    b.add_edge(c_gcp_res, c_gcp_con, "GCP Usage", PALETTE["edge_billing"])
    b.add_edge(c_aws_ce, c_csv, "CSV Export", PALETTE["edge_danger"], waypoints=[(590, 258), (590, 262)])
    b.add_edge(c_gcp_con, c_csv, "CSV Export", PALETTE["edge_danger"], waypoints=[(590, 524), (590, 262)])
    b.add_edge(c_csv, c_sheet, "Copy/Paste", PALETTE["edge_danger"], exit_pt=(0.5, 1.0), entry_pt=(0.5, 0.0))
    b.add_edge(c_sheet, c_gap1, "Distorted Totals", PALETTE["edge_alert"], waypoints=[(890, 392), (890, 262)])
    b.add_edge(c_sheet, c_gap2, "Unallocated", PALETTE["edge_alert"], waypoints=[(890, 392), (890, 390)])
    b.add_edge(c_sheet, c_gap3, "Late Signal", PALETTE["edge_alert"], waypoints=[(890, 392), (890, 518)])
    b.add_edge(c_gap1, c_fin, "Invoice Check", PALETTE["edge_alert"], waypoints=[(1190, 262), (1190, 296)])
    b.add_edge(c_gap3, c_eng, "Ad-hoc Ping", PALETTE["edge_alert"], waypoints=[(1190, 518), (1190, 450)])

    b.add_legend(688)
    b.add_footer(
        746,
        "What Breaks at This Scale? → Trigger for Stage 2 (Cross-Cloud FOCUS Consolidation)",
        "1) Siloed AWS & GCP schemas block product-level cross-cloud totals.  2) Manual CSV joins break past ~10 accounts or $50K/mo.  3) Zero shared historical ledger.",
    )
    return b


# ---------------------------------------------------------------------------
# Stage 2: Cross-Cloud FOCUS Consolidation (Crawl -> Walk)
# ---------------------------------------------------------------------------
def build_stage_2() -> DiagramBuilder:
    b = DiagramBuilder(2, "stage-2", "2. Cross-Cloud FOCUS", 1680, 920)
    b.add_banner(
        title="Cross-Cloud FOCUS Consolidation Lakehouse",
        subtitle="Automated CUR 2.0 + BigQuery Billing exports normalized into a single FOCUS 1.0/1.2 schema",
        phase_badge="INFORM · CRAWL → WALK",
        phase_color="#0284C7",
        metrics=[
            ("Footprint", "10–50 Accounts / Projects"),
            ("Monthly Spend", "$50K – $500K / mo"),
            ("Data Latency", "Daily Batch (6–24h)"),
            ("Allocated", "75–85%"),
            ("Forecast Variance", "±18%"),
        ],
    )

    cols = [(20, 270), (330, 290), (660, 360), (1060, 290), (1390, 270)]
    headers = [
        "1. CLOUD ORG HIERARCHIES",
        "2. AUTOMATED BILLING EXPORTS",
        "3. FOCUS NORMALIZATION HUB",
        "4. UNIFIED VISIBILITY (INFORM)",
        "5. ALIGNED STAKEHOLDERS",
    ]
    for (cx, cw), htext in zip(cols, headers):
        b.add_column_header(cx, 122, cw, htext)

    # Col 1: Orgs
    z_org = b.add_zone("z_org", "Multi-Cloud Org Structure", 20, 162, 270, 588, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_aws_org = b.add_card(
        "aws_org",
        "AWS Organizations",
        "Management + Member Accounts (Prod, Dev, Data)",
        16, 62, 238, 90, z_org, "logos:aws", PALETTE["aws_stroke"]
    )
    c_gcp_org = b.add_card(
        "gcp_org",
        "GCP Org, Folders & Billing",
        "Consolidated Billing Account across Folders/Projects",
        16, 214, 238, 90, z_org, "logos:google-cloud", PALETTE["gcp_stroke"]
    )
    b.add_note_box(
        "org_note",
        "Standardized Tag/Label Policy",
        "Baseline keys enforced at Org level: <b>team, env, service, cost_center</b>.",
        16, 366, 238, 120, z_org, "#FFFFFF", PALETTE["slate_stroke"]
    )

    # Col 2: Automated Exports
    z_exp = b.add_zone("z_exp", "Automated Raw Exports", 330, 162, 290, 588, PALETTE["info_fill"], PALETTE["info_stroke"])
    c_cur = b.add_card(
        "cur",
        "AWS Data Exports (CUR 2.0)",
        "Hourly Parquet landed in central S3 Billing Bucket",
        16, 56, 258, 92, z_exp, "logos:aws-s3", PALETTE["aws_stroke"], badge="AWS"
    )
    c_bq_exp = b.add_card(
        "bq_exp",
        "GCP Detailed Billing + Pricing",
        "Native streaming export to BigQuery Raw Dataset",
        16, 198, 258, 92, z_exp, "gcp:bigquery", PALETTE["gcp_stroke"], badge="GCP"
    )
    c_xfer = b.add_card(
        "xfer",
        "Cross-Cloud Data Bridge",
        "BigQuery Omni / Storage Transfer Service",
        16, 356, 258, 96, z_exp, "gcp:cloud-storage", PALETTE["info_stroke"],
        swap_out="S3↔GCS / Airbyte / Fivetran"
    )
    b.add_note_box(
        "raw_note",
        "Immutable Raw Bronze Layer",
        "Partitioned by billing period; preserves vendor-native columns for auditability.",
        16, 488, 258, 76, z_exp, "#FFFFFF", PALETTE["info_stroke"]
    )

    # Col 3: FOCUS Hub
    z_focus = b.add_zone("z_focus", "Canonical FOCUS Lakehouse", 660, 162, 360, 588, PALETTE["focus_fill"], PALETTE["focus_stroke"])
    c_dbt = b.add_card(
        "dbt",
        "Normalization Pipeline",
        "Maps AWS CUR 2.0 + GCP Export → FOCUS columns",
        16, 54, 328, 92, z_focus, "logos:dbt-icon", PALETTE["focus_stroke"],
        swap_out="AWS Glue / Dataform / Spark"
    )
    c_schema = b.add_card(
        "focus_tbl",
        "FOCUS 1.0 / 1.2 Unified Table",
        "ProviderName · BillingAccountId · SubAccountId<br/>ListCost · ContractedCost · BilledCost · EffectiveCost<br/>UsageQuantity · ChargeCategory · Tags",
        16, 186, 328, 128, z_focus, "focus-schema", PALETTE["focus_stroke"], badge="CANONICAL"
    )
    c_wh = b.add_card(
        "wh",
        "Central FinOps Warehouse",
        "BigQuery Gold FinOps Dataset (SQL-queryable)",
        16, 356, 328, 94, z_focus, "gcp:bigquery", PALETTE["focus_stroke"],
        swap_out="Athena+Iceberg / Snowflake / Databricks"
    )
    b.add_note_box(
        "focus_win",
        "1 SQL Query Across Both Clouds",
        "Vendor SKU & currency differences resolved once in transformation.",
        16, 488, 328, 76, z_focus, "#FFFFFF", PALETTE["focus_stroke"], "#065F46"
    )

    # Col 4: Unified BI
    z_bi = b.add_zone("z_bi", "Single-Pane FinOps BI", 1060, 162, 290, 588, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_looker = b.add_card(
        "bi",
        "Looker / Amazon QuickSight",
        "Unified Cross-Cloud Dashboards & Saved Views",
        16, 62, 258, 96, z_bi, "logos:looker-icon", PALETTE["info_stroke"],
        swap_out="Power BI / Grafana / CloudZero"
    )
    c_kpi = b.add_card(
        "kpi",
        "Core Inform Dashboards",
        "AWS + GCP Spend Trend · Service Mix · Top Movers · Tag Coverage %",
        16, 206, 258, 96, z_bi, "unit-econ", PALETTE["focus_stroke"]
    )
    b.add_note_box(
        "bi_note",
        "Daily Automated Refresh",
        "Replaces 100% of month-end CSV spreadsheets with repeatable daily views.",
        16, 366, 258, 110, z_bi, "#FFFFFF", PALETTE["slate_stroke"]
    )

    # Col 5: Personas
    z_per = b.add_zone("z_per", "Inform Phase Personas", 1390, 162, 270, 588, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_p_finops = b.add_card(
        "p_finops",
        "FinOps Practitioner",
        "Owns FOCUS pipeline & cross-cloud taxonomy",
        16, 62, 238, 92, z_per, "persona-hub", PALETTE["focus_stroke"]
    )
    c_p_fin = b.add_card(
        "p_fin",
        "Finance & FP&A",
        "Single source of truth for cloud accruals & budgets",
        16, 206, 238, 92, z_per, "persona-fin", PALETTE["slate_stroke"]
    )
    c_p_eng = b.add_card(
        "p_eng",
        "Engineering Leads",
        "Self-serve view of AWS + GCP spend by service/env",
        16, 350, 238, 92, z_per, "persona-eng", PALETTE["gcp_stroke"]
    )

    # Edges
    b.add_edge(c_aws_org, c_cur, "CUR 2.0", PALETTE["edge_billing"])
    b.add_edge(c_gcp_org, c_bq_exp, "BQ Export", PALETTE["edge_billing"])
    b.add_edge(c_cur, c_xfer, "Parquet", PALETTE["edge_billing"], exit_pt=(0.5, 1.0), entry_pt=(0.5, 0.0))
    b.add_edge(c_xfer, c_dbt, "AWS Raw", PALETTE["edge_billing"], waypoints=[(640, 566), (640, 262)])
    b.add_edge(c_bq_exp, c_dbt, "GCP Raw", PALETTE["edge_billing"], waypoints=[(640, 406), (640, 262)])
    b.add_edge(c_dbt, c_schema, "FOCUS Map", PALETTE["edge_auto"], exit_pt=(0.5, 1.0), entry_pt=(0.5, 0.0))
    b.add_edge(c_schema, c_wh, "Materialize", PALETTE["edge_auto"], exit_pt=(0.5, 1.0), entry_pt=(0.5, 0.0))
    b.add_edge(c_wh, c_looker, "Gold Views", PALETTE["edge_billing"], waypoints=[(1040, 565), (1040, 272)])
    b.add_edge(c_looker, c_kpi, "Render", PALETTE["edge_billing"], exit_pt=(0.5, 1.0), entry_pt=(0.5, 0.0))
    b.add_edge(c_looker, c_p_finops, "Pipeline KPIs", PALETTE["edge_billing"], waypoints=[(1370, 272), (1370, 270)])
    b.add_edge(c_kpi, c_p_fin, "Monthly Actuals", PALETTE["edge_billing"], waypoints=[(1370, 416), (1370, 414)])
    b.add_edge(c_kpi, c_p_eng, "Team Spend", PALETTE["edge_alert"], waypoints=[(1370, 416), (1370, 558)])

    b.add_legend(768)
    b.add_footer(
        826,
        "What Breaks at This Scale? → Trigger for Stage 3 (Allocation, Amortization & Unit Economics)",
        "1) Shared EKS/GKE clusters & shared VPC/platform pools remain unsplit.  2) Upfront SP/CUD cash spikes distort team bills.  3) Total spend rises without business unit-cost context.",
    )
    return b


# ---------------------------------------------------------------------------
# Stage 3: Allocation, Amortization & Unit Economics (Walk)
# ---------------------------------------------------------------------------
def build_stage_3() -> DiagramBuilder:
    b = DiagramBuilder(3, "stage-3", "3. Allocation & Unit Econ", 1840, 1040)
    b.add_banner(
        title="Allocation, Amortization & Unit Economics Engine",
        subtitle="Adds Kubernetes OpenCost splits, tag hygiene quarantine, SP/CUD amortization & business unit metrics",
        phase_badge="INFORM + OPTIMIZE · WALK",
        phase_color="#2563EB",
        metrics=[
            ("Footprint", "50–250 Accounts / Projects"),
            ("Monthly Spend", "$500K – $3M / mo"),
            ("Data Latency", "Hourly + Daily"),
            ("Allocated", "&gt; 88% (Untagged &lt; 5%)"),
            ("Forecast Variance", "±15%"),
        ],
    )

    cols = [(20, 310), (370, 310), (720, 410), (1170, 320), (1530, 290)]
    headers = [
        "1. CLOUD + K8S + BUSINESS SOURCES",
        "2. INGESTION & TAG HYGIENE GATE",
        "3. 3-PILLAR FINOPS MODELING",
        "4. SHOWBACK & DECISION BI",
        "5. ACCOUNTABLE PERSONAS",
    ]
    for (cx, cw), htext in zip(cols, headers):
        b.add_column_header(cx, 122, cw, htext)

    # Col 1: Sources
    z_src = b.add_zone("z_src", "Billing, Container & Business Inputs", 20, 162, 310, 708, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_aws_cur = b.add_card(
        "aws_cur",
        "AWS CUR 2.0 (S3 Parquet)",
        "Hourly usage, SP/RI line items, Resource IDs",
        16, 52, 278, 84, z_src, "logos:aws-s3", PALETTE["aws_stroke"]
    )
    c_gcp_bq = b.add_card(
        "gcp_bq",
        "GCP Detailed Billing + Pricing",
        "BigQuery billing export + CUD credit lines",
        16, 160, 278, 84, z_src, "gcp:bigquery", PALETTE["gcp_stroke"]
    )
    c_k8s = b.add_card(
        "k8s",
        "K8s Telemetry (EKS + GKE)",
        "OpenCost / Kubecost + Prometheus pod CPU/RAM/idle",
        16, 276, 278, 92, z_src, "logos:kubernetes", PALETTE["k8s_stroke"],
        swap_out="AWS Split Cost / GKE Cost Allocation"
    )
    c_cmdb = b.add_card(
        "cmdb",
        "CMDB & Org Hierarchy",
        "Backstage service catalog, Cost Centers, Squads",
        16, 404, 278, 88, z_src, "cmdb-org", PALETTE["info_stroke"]
    )
    c_biz = b.add_card(
        "biz",
        "Business Volume Telemetry",
        "Orders, API Calls, Active Customers (Driver KPIs)",
        16, 520, 278, 88, z_src, "unit-econ", PALETTE["info_stroke"]
    )

    # Col 2: Ingestion & Hygiene Gate
    z_gate = b.add_zone("z_gate", "Ingestion & Tag Quality Gate", 370, 162, 310, 650, PALETTE["warn_fill"], PALETTE["warn_stroke"])
    c_ing = b.add_card(
        "ing",
        "Unified Raw + K8s Ingestion",
        "Joins cloud node IDs with K8s pod/namespace metrics",
        16, 56, 278, 92, z_gate, "logos:aws-glue", PALETTE["info_stroke"],
        swap_out="BigQuery Dataform / Dataflow"
    )
    c_tag = b.add_card(
        "tag_gate",
        "Tag & Label Quality Gate",
        "Validates team, env, cost_center; tracks 24h AWS lag",
        16, 198, 278, 96, z_gate, "tag-gate", PALETTE["warn_stroke"]
    )
    c_quar = b.add_card(
        "quar",
        "Unallocated Quarantine Pool",
        "Target &lt; 5% untagged; flags drift to Eng Leads",
        16, 344, 278, 96, z_gate, "anomaly", PALETTE["danger_stroke"], badge="&lt; 5% SLA"
    )
    b.add_note_box(
        "gate_note",
        "Showback Hygiene Rule",
        "Resources missing mandatory tags inherit Org/Project defaults or land in Unallocated Queue.",
        16, 484, 278, 96, z_gate, "#FFFFFF", PALETTE["warn_stroke"], "#92400E"
    )

    # Col 3: 3-Pillar Modeling Engine
    z_mod = b.add_zone("z_mod", "FOCUS Modeling Engine (dbt / Dataform)", 720, 162, 410, 708, PALETTE["focus_fill"], PALETTE["focus_stroke"])
    c_amort = b.add_card(
        "amort",
        "1. Amortization & Rate Engine",
        "BilledCost (Cash) vs. EffectiveCost (Amortized SP/RI/CUD)<br/>Computes ESR, Coverage %, Utilization %, Unused Waste & Fully Loaded Cost",
        16, 62, 378, 120, z_mod, "amortization", PALETTE["focus_stroke"], badge="FOCUS"
    )
    c_split = b.add_card(
        "split",
        "2. K8s & Shared Cost Waterfall",
        "Splits EKS/GKE namespace + idle costs; allocates Shared Platform, VPC & Security via Proportional / Even / Fixed % rules",
        16, 224, 378, 120, z_mod, "logos:prometheus", PALETTE["k8s_stroke"]
    )
    c_unit = b.add_card(
        "unit",
        "3. Unit Economics & Driver Forecast",
        "EffectiveCost ÷ Business Volume → $/1k API Calls, $/Order, $/User<br/>Feeds driver-based forecast model (±15% Walk target)",
        16, 386, 378, 120, z_mod, "unit-econ", PALETTE["gcp_stroke"]
    )
    b.add_note_box(
        "gold_note",
        "Golden FinOps Mart (AWS + GCP + K8s)",
        "Every dollar classified: <b>Direct + Shared + Idle + Unused Commitment</b>.",
        16, 548, 378, 92, z_mod, "#FFFFFF", PALETTE["focus_stroke"], "#065F46"
    )

    # Col 4: Decision BI
    z_bi = b.add_zone("z_bi", "Decision-Grade Showback & BI", 1170, 162, 320, 708, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_show = b.add_card(
        "showback",
        "Team Showback Scorecards",
        "Direct + Shared + K8s Idle spend per product squad",
        16, 72, 288, 100, z_bi, "logos:looker-icon", PALETTE["info_stroke"],
        swap_out="QuickSight / Power BI"
    )
    c_ledger = b.add_card(
        "ledger",
        "Commitment & Rate Ledger",
        "Cash vs. Amortized accruals, ESR & Unused SP/CUD waste",
        16, 240, 288, 100, z_bi, "focus-schema", PALETTE["focus_stroke"]
    )
    c_iron = b.add_card(
        "iron",
        "Unit Cost & Iron Triangle BI",
        "Cloud margin views: Cost vs. Speed vs. Quality trade-offs",
        16, 408, 288, 100, z_bi, "unit-econ", PALETTE["gcp_stroke"]
    )

    # Col 5: Personas
    z_per = b.add_zone("z_per", "Cross-Functional Personas", 1530, 162, 290, 708, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_p_eng = b.add_card(
        "p_eng",
        "Engineering Squads",
        "Review weekly Showback & K8s namespace idle",
        16, 62, 258, 96, z_per, "persona-eng", PALETTE["gcp_stroke"]
    )
    c_p_prod = b.add_card(
        "p_prod",
        "Product Managers",
        "Track unit margin ($/Order) & feature pricing",
        16, 206, 258, 96, z_per, "persona-exec", PALETTE["saas_stroke"]
    )
    c_p_fin = b.add_card(
        "p_fin",
        "Finance & FP&A",
        "Amortized accruals & ±15% driver-based forecasts",
        16, 350, 258, 96, z_per, "persona-fin", PALETTE["slate_stroke"]
    )
    c_p_hub = b.add_card(
        "p_hub",
        "FinOps Practitioner",
        "Tunes allocation rules & commitment portfolio",
        16, 494, 258, 96, z_per, "persona-hub", PALETTE["focus_stroke"]
    )

    # Edges
    b.add_edge(c_aws_cur, c_ing, "CUR", PALETTE["edge_billing"], waypoints=[(350, 256), (350, 270)])
    b.add_edge(c_gcp_bq, c_ing, "BQ", PALETTE["edge_billing"], waypoints=[(350, 364), (350, 270)])
    b.add_edge(c_k8s, c_ing, "Pod Metrics", PALETTE["edge_telemetry"], dashed=True, waypoints=[(350, 484), (350, 270)])
    b.add_edge(c_ing, c_tag, "Validate", PALETTE["edge_billing"], exit_pt=(0.5, 1.0), entry_pt=(0.5, 0.0))
    b.add_edge(c_tag, c_quar, "Missing Tags", PALETTE["edge_alert"], exit_pt=(0.5, 1.0), entry_pt=(0.5, 0.0))

    b.add_edge(c_tag, c_amort, "Clean Rows", PALETTE["edge_billing"], waypoints=[(700, 408), (700, 284)])
    b.add_edge(c_tag, c_split, "K8s + Cloud", PALETTE["edge_billing"], waypoints=[(700, 408), (700, 446)])
    b.add_edge(c_cmdb, c_split, "Org Rules", PALETTE["edge_telemetry"], dashed=True, waypoints=[(350, 610), (350, 845), (700, 845), (700, 446)])
    b.add_edge(c_biz, c_unit, "Driver KPIs", PALETTE["edge_telemetry"], dashed=True, waypoints=[(350, 726), (350, 858), (705, 858), (705, 608)])
    b.add_edge(c_split, c_unit, "Allocated Cost", PALETTE["edge_auto"], exit_pt=(0.5, 1.0), entry_pt=(0.5, 0.0))

    b.add_edge(c_split, c_show, "Showback", PALETTE["edge_billing"], waypoints=[(1150, 446), (1150, 284)])
    b.add_edge(c_amort, c_ledger, "Amortized", PALETTE["edge_auto"], waypoints=[(1150, 284), (1150, 452)])
    b.add_edge(c_unit, c_iron, "Unit Margin", PALETTE["edge_billing"], waypoints=[(1150, 608), (1150, 620)])

    b.add_edge(c_show, c_p_eng, "Weekly Score", PALETTE["edge_alert"], waypoints=[(1510, 284), (1510, 272)])
    b.add_edge(c_iron, c_p_prod, "Unit KPI", PALETTE["edge_billing"], waypoints=[(1510, 620), (1510, 416)])
    b.add_edge(c_ledger, c_p_fin, "Accruals", PALETTE["edge_billing"], waypoints=[(1510, 452), (1510, 560)])
    b.add_edge(c_ledger, c_p_hub, "ESR & Waste", PALETTE["edge_auto"], waypoints=[(1510, 452), (1510, 704)])

    b.add_legend(888)
    b.add_footer(
        946,
        "What Breaks at This Scale? → Trigger for Stage 4 (Automated Governance & FinOps-as-Code)",
        "1) Dashboards report yesterday's waste reactively — runaway BigQuery scans & zombies aren't stopped in real time.  2) Broken tags slip into production via unguarded Terraform PRs.",
    )
    return b


# ---------------------------------------------------------------------------
# Stage 4: Automated Governance & FinOps-as-Code (Walk -> Run)
# ---------------------------------------------------------------------------
def build_stage_4() -> DiagramBuilder:
    b = DiagramBuilder(4, "stage-4", "4. Automated Governance", 1920, 1080)
    b.add_banner(
        title="Automated Governance, Real-Time Anomalies & FinOps-as-Code",
        subtitle="Shift-left CI/CD cost gates + EventBridge/Pub/Sub event bus driving closed-loop remediation & commitments",
        phase_badge="OPTIMIZE + OPERATE · WALK → RUN",
        phase_color="#059669",
        metrics=[
            ("Footprint", "250–1,000 Accounts / Projects"),
            ("Monthly Spend", "$3M – $15M / mo"),
            ("Data Latency", "Near Real-Time + Hourly"),
            ("Allocated", "&gt; 92%"),
            ("Forecast Variance", "±12%"),
        ],
    )

    cols = [(20, 340), (400, 310), (750, 420), (1210, 340), (1590, 310)]
    headers = [
        "1. SHIFT-LEFT & LIVE SIGNALS",
        "2. DUAL-SPEED EVENT BACKBONE",
        "3. AUTOMATED FINOPS ENGINES",
        "4. CLOSED-LOOP WORKFLOWS",
        "5. DISTRIBUTED PERSONAS",
    ]
    for (cx, cw), htext in zip(cols, headers):
        b.add_column_header(cx, 122, cw, htext)

    # Col 1: Shift-Left & Signals
    z_sig = b.add_zone("z_sig", "Pre-Deploy & Runtime Signals", 20, 162, 340, 748, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_iac = b.add_card(
        "iac",
        "Shift-Left CI/CD Cost Gate",
        "GitHub Actions + Terraform + Infracost + OPA/Kyverno (blocks untagged & high-cost PRs)",
        16, 54, 308, 100, z_sig, "logos:terraform-icon", PALETTE["focus_stroke"], badge="PRE-DEPLOY"
    )
    c_aws_sig = b.add_card(
        "aws_sig",
        "AWS Billing + Live Telemetry",
        "CUR 2.0 + CloudWatch + Compute Optimizer + Cost Anomaly Detection",
        16, 198, 308, 100, z_sig, "logos:aws-cloudwatch", PALETTE["aws_stroke"]
    )
    c_gcp_sig = b.add_card(
        "gcp_sig",
        "GCP Billing + Recommender",
        "BigQuery Export + Cloud Monitoring + Recommender API",
        16, 342, 308, 100, z_sig, "gcp:cloud-monitoring", PALETTE["gcp_stroke"]
    )
    c_k8s_sig = b.add_card(
        "k8s_sig",
        "Live K8s Pod & GPU Telemetry",
        "OpenCost / Kubecost + Cluster Autoscaler / Karpenter",
        16, 486, 308, 100, z_sig, "logos:kubernetes", PALETTE["k8s_stroke"]
    )

    # Col 2: Dual-Speed Backbone
    z_bus = b.add_zone("z_bus", "Dual-Speed Data & Event Bus", 400, 162, 310, 748, PALETTE["info_fill"], PALETTE["info_stroke"])
    c_gold = b.add_card(
        "gold",
        "FOCUS Gold Mart (Stage 3)",
        "Hourly/Daily Allocated, Amortized & Unit Cost ledger",
        16, 92, 278, 110, z_bus, "focus-schema", PALETTE["focus_stroke"]
    )
    c_eb = b.add_card(
        "eb",
        "AWS EventBridge Bus",
        "Streams budget breach, idle EC2/EBS & anomaly events",
        16, 286, 278, 104, z_bus, "logos:aws-eventbridge", PALETTE["aws_stroke"]
    )
    c_ps = b.add_card(
        "ps",
        "GCP Pub/Sub Event Stream",
        "Streams BigQuery slot spikes, CUD drift & idle signals",
        16, 444, 278, 104, z_bus, "gcp:pubsub", PALETTE["gcp_stroke"]
    )
    b.add_note_box(
        "bus_note",
        "Speed Matters",
        "Batch Gold Mart powers financial precision; Event Bus triggers remediation in minutes.",
        16, 600, 278, 96, z_bus, "#FFFFFF", PALETTE["info_stroke"]
    )

    # Col 3: 3 Automated Engines
    z_eng = b.add_zone("z_eng", "Automated Optimization & Governance", 750, 162, 420, 748, PALETTE["focus_fill"], PALETTE["focus_stroke"])
    c_anom = b.add_card(
        "anom",
        "1. ML Anomaly & Forensics Engine",
        "Weekday-aware baselines (no naive static limits) + root-cause attribution (deployer, SKU, BigQuery job)",
        16, 66, 388, 126, z_eng, "anomaly", PALETTE["danger_stroke"], badge="INFORM/OPERATE"
    )
    c_opt = b.add_card(
        "opt",
        "2. Auto-Remediation & Guardrails",
        "Lambda / Cloud Functions non-prod parking, zombie EBS/IP cleanup, gp2→gp3 & P95/P99 rightsizing PR bot",
        16, 250, 388, 126, z_eng, "logos:aws-lambda", PALETTE["focus_stroke"],
        swap_out="Cloud Custodian / GCP Cloud Functions"
    )
    c_wat = b.add_card(
        "wat",
        "3. Commitment Waterline Engine",
        "Programmatic AWS SP/RI + GCP Flex/Resource CUD optimizer; tracks x86→ARM migrations & utilization drift",
        16, 434, 388, 126, z_eng, "waterline", PALETTE["k8s_stroke"], badge="RATE OPT"
    )
    b.add_note_box(
        "guard_note",
        "Policy-as-Code Safety",
        "Auto-parking & zombie cleanup require opt-in tags or grace windows + dry-run audit log.",
        16, 604, 388, 92, z_eng, "#FFFFFF", PALETTE["focus_stroke"], "#065F46"
    )

    # Col 4: Closed-Loop Workflow
    z_wf = b.add_zone("z_wf", "Closed-Loop Developer Workflow", 1210, 162, 340, 748, PALETTE["warn_fill"], PALETTE["warn_stroke"])
    c_slack = b.add_card(
        "slack",
        "ChatOps Real-Time Alerts",
        "Slack / MS Teams anomaly triage directly to owning channel",
        16, 66, 308, 102, z_wf, "logos:slack-icon", PALETTE["warn_stroke"]
    )
    c_jira = b.add_card(
        "jira",
        "ROI-Ranked Auto-Tickets",
        "Jira / Linear rightsizing tickets + PagerDuty for runaway spend",
        16, 232, 308, 102, z_wf, "logos:jira", PALETTE["gcp_stroke"]
    )
    c_portal = b.add_card(
        "portal",
        "Developer Self-Service Portal",
        "Backstage FinOps plugin + Looker/QuickSight unit cost views",
        16, 398, 308, 102, z_wf, "logos:looker-icon", PALETTE["focus_stroke"]
    )
    c_git = b.add_card(
        "git_pr",
        "Automated Rightsizing PRs",
        "Opens Terraform/K8s PRs with P95/P99 evidence & savings $",
        16, 564, 308, 102, z_wf, "logos:github-actions", PALETTE["focus_stroke"]
    )

    # Col 5: Distributed Personas
    z_per = b.add_zone("z_per", "Empowered Edge Personas", 1590, 162, 310, 748, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_p_eng = b.add_card(
        "p_eng",
        "Product & App Engineers",
        "Fix cost in PRs & Slack before waste hits the bill",
        16, 66, 278, 102, z_per, "persona-eng", PALETTE["gcp_stroke"]
    )
    c_p_plat = b.add_card(
        "p_plat",
        "Platform / SRE Team",
        "Operates K8s bin-packing, Karpenter & CI/CD gates",
        16, 232, 278, 102, z_per, "logos:kubernetes", PALETTE["k8s_stroke"]
    )
    c_p_hub = b.add_card(
        "p_hub",
        "FinOps Central Hub",
        "Governs global policies, ML baselines & commitment buys",
        16, 398, 278, 102, z_per, "persona-hub", PALETTE["focus_stroke"]
    )
    c_p_fin = b.add_card(
        "p_fin",
        "Finance & FP&A",
        "Confident ±12% Run-grade forecast & variance control",
        16, 564, 278, 102, z_per, "persona-fin", PALETTE["slate_stroke"]
    )

    # Edges
    b.add_edge(c_iac, c_gold, "PR Policy Log", PALETTE["edge_auto"], waypoints=[(380, 266), (380, 308)])
    b.add_edge(c_aws_sig, c_gold, "CUR 2.0", PALETTE["edge_billing"], waypoints=[(380, 410), (380, 308)])
    b.add_edge(c_aws_sig, c_eb, "Alerts", PALETTE["edge_alert"], waypoints=[(380, 410), (380, 500)])
    b.add_edge(c_gcp_sig, c_ps, "Signals", PALETTE["edge_telemetry"], dashed=True, waypoints=[(380, 554), (380, 658)])
    b.add_edge(c_k8s_sig, c_gold, "Pod Waste", PALETTE["edge_telemetry"], dashed=True, waypoints=[(380, 698), (380, 308)])

    b.add_edge(c_gold, c_anom, "Baselines", PALETTE["edge_billing"], waypoints=[(730, 308), (730, 290)])
    b.add_edge(c_eb, c_anom, "Events", PALETTE["edge_alert"], waypoints=[(730, 500), (730, 290)])
    b.add_edge(c_ps, c_opt, "Idle Trigger", PALETTE["edge_auto"], waypoints=[(730, 658), (730, 474)])
    b.add_edge(c_gold, c_wat, "30d Coverage", PALETTE["edge_auto"], waypoints=[(730, 308), (730, 658)])

    b.add_edge(c_anom, c_slack, "Forensics", PALETTE["edge_alert"], waypoints=[(1190, 290), (1190, 278)])
    b.add_edge(c_anom, c_jira, "Incident", PALETTE["edge_alert"], waypoints=[(1190, 290), (1190, 444)])
    b.add_edge(c_opt, c_git, "Rightsizing PR", PALETTE["edge_auto"], waypoints=[(1190, 474), (1190, 776)])
    b.add_edge(c_wat, c_portal, "ESR & CUDs", PALETTE["edge_billing"], waypoints=[(1190, 658), (1190, 610)])

    b.add_edge(c_slack, c_p_eng, "Triage", PALETTE["edge_alert"], waypoints=[(1570, 278), (1570, 278)])
    b.add_edge(c_git, c_p_eng, "Merge PR", PALETTE["edge_auto"], waypoints=[(1570, 776), (1570, 278)])
    b.add_edge(c_jira, c_p_plat, "Infra Action", PALETTE["edge_billing"], waypoints=[(1570, 444), (1570, 444)])
    b.add_edge(c_portal, c_p_hub, "Govern", PALETTE["edge_auto"], waypoints=[(1570, 610), (1570, 610)])
    b.add_edge(c_portal, c_p_fin, "±12% Forecast", PALETTE["edge_billing"], waypoints=[(1570, 610), (1570, 776)])

    b.add_legend(928)
    b.add_footer(
        986,
        "What Breaks at This Scale? → Trigger for Stage 5 (Enterprise Global Scale, SaaS/AI Scopes & ERP Mesh)",
        "1) Cloud IaaS/PaaS is automated, but Snowflake, Databricks, Datadog & AI/LLM token bills sit outside FinOps.  2) M&A multi-org FX, private EDP deals & automated ERP GL chargeback require an Enterprise Mesh.",
    )
    return b


# ---------------------------------------------------------------------------
# Stage 5: Enterprise Global Scale (Run)
# ---------------------------------------------------------------------------
def build_stage_5() -> DiagramBuilder:
    b = DiagramBuilder(5, "stage-5", "5. Enterprise Scale", 2060, 1180)
    b.add_banner(
        title="Enterprise Global Scale: Multi-Org Mesh, FinOps Scopes & ERP Chargeback",
        subtitle="Unified Cloud + Kubernetes + SaaS + AI/GPU + Sustainability ledger wired into ERP GL & Hub-and-Spoke CoE",
        phase_badge="FULL LIFECYCLE · RUN",
        phase_color="#7C3AED",
        metrics=[
            ("Footprint", "1,000+ Accounts / Multi-Org"),
            ("Annual Spend", "$15M – $200M+ / yr"),
            ("Coverage", "Cloud + K8s + SaaS + AI + Carbon"),
            ("Allocated", "&gt; 95%"),
            ("Forecast Variance", "±12% (Driver-Based)"),
        ],
    )

    cols = [(20, 380), (440, 340), (820, 450), (1310, 360), (1710, 330)]
    headers = [
        "1. MULTI-ORG & FINOPS SCOPES",
        "2. FEDERATED FOCUS 1.2+ MESH",
        "3. ENTERPRISE CORE INTELLIGENCE",
        "4. ERP, ITSM & EXECUTIVE BI",
        "5. HUB-AND-SPOKE OPERATING MODEL",
    ]
    for (cx, cw), htext in zip(cols, headers):
        b.add_column_header(cx, 122, cw, htext)

    # Col 1: 4 Scope Pillars
    z_sc = b.add_zone("z_sc", "FinOps Foundation Scopes", 20, 162, 380, 848, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_sc_cloud = b.add_card(
        "sc_cloud",
        "1. Multi-Org Public Cloud",
        "Multiple AWS Orgs (CUR 2.0 + EDP) + GCP Orgs (BQ + Private Pricing)",
        16, 54, 348, 96, z_sc, "logos:aws", PALETTE["aws_stroke"],
        swap_out="Extensible to Azure EA/MCA & OCI"
    )
    c_sc_k8s = b.add_card(
        "sc_k8s",
        "2. Global K8s & GPU Fleets",
        "Multi-region EKS + GKE clusters (OpenCost/Kubecost + GPU slicing & idle split)",
        16, 178, 348, 96, z_sc, "gcp:google-kubernetes-engine", PALETTE["k8s_stroke"]
    )
    c_sc_saas = b.add_card(
        "sc_saas",
        "3. SaaS & Data Platform Scope",
        "Snowflake, Databricks, Datadog, MongoDB Atlas (FOCUS SaaS billing exports)",
        16, 302, 348, 96, z_sc, "logos:snowflake-icon", PALETTE["saas_stroke"], badge="FOCUS SAAS"
    )
    c_sc_ai = b.add_card(
        "sc_ai",
        "4. AI / LLM, Licensing & Carbon",
        "Bedrock / Vertex AI / OpenAI token telemetry, GPU util, Enterprise Licenses & gCO2e",
        16, 426, 348, 100, z_sc, "logos:aws-bedrock", PALETTE["gcp_stroke"], badge="AI + ESG"
    )
    c_sc_cicd = b.add_card(
        "sc_cicd",
        "5. Global Shift-Left Policy Signals",
        "Enterprise Terraform/GitHub Actions + Infracost + OPA gates across BUs",
        16, 554, 348, 92, z_sc, "logos:github-actions", PALETTE["focus_stroke"]
    )
    b.add_note_box(
        "sc_note",
        "Unified Scope Boundary",
        "Every dollar of Cloud, Container, Data SaaS & GenAI compute enters the same mesh.",
        16, 682, 348, 110, z_sc, "#FFFFFF", PALETTE["slate_stroke"]
    )

    # Col 2: Federated Mesh
    z_mesh = b.add_zone("z_mesh", "Federated Ingestion & FOCUS Hub", 440, 162, 340, 848, PALETTE["info_fill"], PALETTE["info_stroke"])
    c_col = b.add_card(
        "col",
        "Multi-Region Event & Batch Collector",
        "S3 + GCS + Kafka / Pub/Sub + EventBridge federated streams",
        16, 72, 308, 108, z_mesh, "gcp:pubsub", PALETTE["info_stroke"]
    )
    c_hub = b.add_card(
        "hub",
        "Enterprise FOCUS 1.2+ Hub",
        "Multi-Currency FX Engine · EDP/Private Discount Redistribution · M&A Entity Mapping",
        16, 232, 308, 120, z_mesh, "focus-schema", PALETTE["focus_stroke"], badge="99.9% SLA"
    )
    c_dq = b.add_card(
        "dq",
        "Automated Tag & Entity Governance",
        "CMDB / Cost Center reconciliation; &gt;95% cost allocation SLA",
        16, 404, 308, 108, z_mesh, "tag-gate", PALETTE["warn_stroke"]
    )
    b.add_note_box(
        "mesh_note",
        "Data Mesh Contracts",
        "Each BU & SaaS vendor publishes schema-validated FOCUS 1.2+ datasets with lineage.",
        16, 574, 308, 130, z_mesh, "#FFFFFF", PALETTE["info_stroke"], "#0369A1"
    )

    # Col 3: Enterprise Core Intelligence
    z_core = b.add_zone("z_core", "Enterprise FinOps Intelligence Core", 820, 162, 450, 848, PALETTE["focus_fill"], PALETTE["focus_stroke"])
    c_gl = b.add_card(
        "gl",
        "1. Golden Ledger, Unit Margin & GreenOps",
        "Full List / Contracted / Billed / EffectiveCost · Multi-tier Shared Waterfalls · Product P&L Unit Cost & Carbon Intensity (gCO2e / unit)",
        16, 68, 418, 130, z_core, "carbon-esg", PALETTE["focus_stroke"], badge="RUN"
    )
    c_treas = b.add_card(
        "treas",
        "2. Centralized Commitment Treasury",
        "Cross-Org AWS SP + GCP Flex/Resource CUD + Snowflake/Datadog Commit burn-down & EDP renewal modeling",
        16, 250, 418, 126, z_core, "waterline", PALETTE["k8s_stroke"], badge="&gt;80% COV"
    )
    c_cop = b.add_card(
        "cop",
        "3. Policy Mesh, Auto-Ops & AI FinOps Copilot",
        "Global SCPs/Org Policies · ML Anomaly & Auto-Remediation · Natural-Language SQL AI FinOps Copilot over FOCUS Gold",
        16, 428, 418, 130, z_core, "ai-copilot", PALETTE["saas_stroke"], badge="GEN-AI"
    )
    b.add_note_box(
        "core_note",
        "Cross-Cloud Rate Arbitrage",
        "Evaluates GPU/compute placement, EDP tier attainment, and token caching ROI continuously.",
        16, 614, 418, 114, z_core, "#FFFFFF", PALETTE["focus_stroke"], "#065F46"
    )

    # Col 4: Enterprise Systems
    z_sys = b.add_zone("z_sys", "Enterprise Financial & Eng Systems", 1310, 162, 360, 848, PALETTE["slate_fill"], PALETTE["slate_stroke"])
    c_erp = b.add_card(
        "erp",
        "ERP / General Ledger Chargeback",
        "Automated monthly Journal Entries → SAP / NetSuite / Workday (GL Chargeback & Accruals)",
        16, 72, 328, 116, z_sys, "erp-gl", PALETTE["slate_stroke"], badge="CHARGEBACK"
    )
    c_itsm = b.add_card(
        "itsm",
        "ITSM & Developer Ecosystem",
        "ServiceNow / Jira / Slack / Backstage Portal (automated ROI & anomaly closed loop)",
        16, 254, 328, 112, z_sys, "logos:jira", PALETTE["gcp_stroke"]
    )
    c_exec_bi = b.add_card(
        "exec_bi",
        "Executive & Procurement BI",
        "Board Cloud P&L, Vendor EDP Negotiation Packs, ESG & Carbon Reporting",
        16, 432, 328, 112, z_sys, "logos:looker-icon", PALETTE["info_stroke"],
        swap_out="QuickSight / Power BI"
    )
    b.add_note_box(
        "sys_note",
        "Automated Audit Trail",
        "Every GL journal entry traces back to raw cloud/SaaS line items in seconds.",
        16, 610, 328, 114, z_sys, "#FFFFFF", PALETTE["slate_stroke"]
    )

    # Col 5: Hub-and-Spoke Operating Model
    z_coe = b.add_zone("z_coe", "Federated Hub-and-Spoke CoE", 1710, 162, 330, 848, PALETTE["saas_fill"], PALETTE["saas_stroke"])
    c_hub_p = b.add_card(
        "hub_p",
        "Central FinOps CoE (Hub)",
        "Standards, FOCUS mesh, tooling, global commitments & enablement",
        16, 68, 298, 108, z_coe, "persona-hub", PALETTE["focus_stroke"]
    )
    c_spokes = b.add_card(
        "spokes",
        "Embedded BU Champions (Spokes)",
        "Drive squad unit economics, rightsizing & AI cost hygiene",
        16, 224, 298, 108, z_coe, "persona-eng", PALETTE["gcp_stroke"]
    )
    c_cfo = b.add_card(
        "cfo",
        "CFO, FP&A & Procurement",
        "GL chargeback, ±12% forecast & multi-year EDP/CUD deals",
        16, 380, 298, 108, z_coe, "persona-fin", PALETTE["slate_stroke"]
    )
    c_cto = b.add_card(
        "cto",
        "CTO, VP Eng & Product",
        "Architecture ROI, AI gross margin & COGS optimization",
        16, 536, 298, 108, z_coe, "persona-exec", PALETTE["saas_stroke"]
    )
    c_esg = b.add_card(
        "esg",
        "Sustainability / GreenOps",
        "Region carbon intensity & ESG compliance reporting",
        16, 692, 298, 108, z_coe, "carbon-esg", PALETTE["focus_stroke"]
    )

    # Edges
    b.add_edge(c_sc_cloud, c_col, "Multi-Org", PALETTE["edge_billing"], waypoints=[(420, 264), (420, 288)])
    b.add_edge(c_sc_k8s, c_col, "K8s/GPU", PALETTE["edge_telemetry"], dashed=True, waypoints=[(420, 388), (420, 288)])
    b.add_edge(c_sc_saas, c_col, "SaaS FOCUS", PALETTE["edge_billing"], waypoints=[(420, 512), (420, 288)])
    b.add_edge(c_sc_ai, c_col, "Tokens+CO2", PALETTE["edge_telemetry"], dashed=True, waypoints=[(420, 638), (420, 288)])
    b.add_edge(c_sc_cicd, c_dq, "PR Gates", PALETTE["edge_auto"], waypoints=[(420, 762), (420, 620)])

    b.add_edge(c_col, c_hub, "Normalize", PALETTE["edge_billing"], exit_pt=(0.5, 1.0), entry_pt=(0.5, 0.0))
    b.add_edge(c_hub, c_dq, "Enrich", PALETTE["edge_telemetry"], dashed=True, exit_pt=(0.5, 1.0), entry_pt=(0.5, 0.0))

    b.add_edge(c_hub, c_gl, "FOCUS 1.2+", PALETTE["edge_auto"], waypoints=[(800, 454), (800, 295)])
    b.add_edge(c_hub, c_treas, "Burn Rate", PALETTE["edge_billing"], waypoints=[(800, 454), (800, 475)])
    b.add_edge(c_dq, c_cop, "Policy Events", PALETTE["edge_alert"], waypoints=[(800, 620), (800, 655)])

    b.add_edge(c_gl, c_erp, "Journal Entries", PALETTE["edge_auto"], waypoints=[(1290, 295), (1290, 292)])
    b.add_edge(c_cop, c_itsm, "Auto-Ops / Bot", PALETTE["edge_alert"], waypoints=[(1290, 655), (1290, 472)])
    b.add_edge(c_treas, c_exec_bi, "EDP & Margin", PALETTE["edge_billing"], waypoints=[(1290, 475), (1290, 650)])
    b.add_edge(c_gl, c_exec_bi, "P&L + ESG", PALETTE["edge_auto"], waypoints=[(1290, 295), (1295, 295), (1295, 650)])

    b.add_edge(c_exec_bi, c_hub_p, "CoE Intel", PALETTE["edge_billing"], waypoints=[(1690, 650), (1690, 284)])
    b.add_edge(c_itsm, c_spokes, "BU Actions", PALETTE["edge_alert"], waypoints=[(1690, 472), (1690, 440)])
    b.add_edge(c_erp, c_cfo, "GL Close", PALETTE["edge_auto"], waypoints=[(1690, 292), (1690, 596)])
    b.add_edge(c_exec_bi, c_cto, "AI Margin", PALETTE["edge_billing"], waypoints=[(1690, 650), (1690, 752)])
    b.add_edge(c_exec_bi, c_esg, "Carbon KPI", PALETTE["edge_auto"], waypoints=[(1690, 650), (1690, 908)])

    b.add_legend(1028)
    b.add_footer(
        1086,
        "Enterprise Run-State Benchmarks (FinOps Certified Practitioner & FOCUS Standard)",
        "&gt;95% Cost Allocation  ·  ±12% Driver-Based Forecast Variance  ·  &gt;80% Commitment Coverage / &gt;95% Utilization  ·  Real-Time Unit Cost &amp; Carbon per Customer  ·  Automated ERP GL Chargeback",
        is_run_state=True,
    )
    return b


STAGE_SPECS = [
    ("stage-01-single-cloud-native.drawio", build_stage_1),
    ("stage-02-cross-cloud-focus-consolidation.drawio", build_stage_2),
    ("stage-03-allocation-amortization-unit-economics.drawio", build_stage_3),
    ("stage-04-automated-governance-finops-as-code.drawio", build_stage_4),
    ("stage-05-enterprise-global-scale.drawio", build_stage_5),
]


def write_xml(root: ET.Element, out_path: str) -> None:
    ET.indent(root, space="  ")
    xml_bytes = ET.tostring(root, encoding="utf-8", xml_declaration=False)
    with open(out_path, "wb") as f:
        f.write(xml_bytes + b"\n")


def generate_all() -> List[str]:
    generated: List[str] = []
    deck_root = ET.Element(
        "mxfile",
        {
            "host": "app.diagrams.net",
            "agent": "FinOpsDiagramBuilder/1.0",
            "version": "24.7.17",
            "pages": str(len(STAGE_SPECS)),
        },
    )

    for filename, builder_fn in STAGE_SPECS:
        builder = builder_fn()
        diagram_el = builder.to_diagram_element()

        # Standalone file
        single_root = ET.Element(
            "mxfile",
            {
                "host": "app.diagrams.net",
                "agent": "FinOpsDiagramBuilder/1.0",
                "version": "24.7.17",
                "pages": "1",
            },
        )
        single_root.append(diagram_el)
        single_path = os.path.join(DIAGRAMS_DIR, filename)
        write_xml(single_root, single_path)
        generated.append(single_path)

        # Append copy to multi-page deck
        deck_root.append(builder.to_diagram_element())

    deck_path = os.path.join(DIAGRAMS_DIR, "finops-cross-cloud-pipeline-series.drawio")
    write_xml(deck_root, deck_path)
    generated.append(deck_path)
    return generated


def validate_drawio_file(path: str, expected_diagrams: int) -> List[str]:
    errors: List[str] = []
    tree = ET.parse(path)
    mxfile = tree.getroot()
    if mxfile.tag != "mxfile":
        return [f"{path}: root tag is '{mxfile.tag}', expected 'mxfile'"]

    diagrams = mxfile.findall("diagram")
    if len(diagrams) != expected_diagrams:
        errors.append(f"{path}: expected {expected_diagrams} <diagram> tabs, found {len(diagrams)}")

    seen_diag_ids = set()
    seen_cell_ids_global = set()

    for diag in diagrams:
        d_id = diag.attrib.get("id", "")
        d_name = diag.attrib.get("name", "")
        if not d_id or d_id in seen_diag_ids:
            errors.append(f"{path}: duplicate or empty diagram id '{d_id}'")
        seen_diag_ids.add(d_id)

        root_el = diag.find("./mxGraphModel/root")
        if root_el is None:
            errors.append(f"{path} [{d_name}]: missing mxGraphModel/root")
            continue

        cells = root_el.findall("mxCell")
        vertices: Dict[str, Tuple[str, float, float, float, float]] = {}
        containers = set()
        edges: List[Tuple[str, str, str, List[Tuple[float, float]]]] = []

        for c in cells:
            cid = c.attrib.get("id", "")
            if cid not in ("0", "1"):
                if cid in seen_cell_ids_global:
                    errors.append(f"{path} [{d_name}]: duplicate global cell id '{cid}'")
                seen_cell_ids_global.add(cid)

            style = c.attrib.get("style", "")
            if "img/lib/" in style:
                errors.append(f"{path} [{d_name}] cell {cid}: external img/lib/ path found")
            if "data:image/svg+xml;base64" in style:
                errors.append(f"{path} [{d_name}] cell {cid}: forbidden ;base64 in data URI")
            if "image=data:image/svg+xml," in style:
                for part in style.split(";"):
                    if part.startswith("image=data:image/svg+xml,"):
                        encoded_svg = part[len("image=data:image/svg+xml,"):]
                        try:
                            svg_text = urllib.parse.unquote(encoded_svg)
                            svg_root = ET.fromstring(svg_text)
                            if not svg_root.tag.endswith("svg"):
                                errors.append(f"{path} [{d_name}] cell {cid}: embedded image root is not <svg>")
                        except Exception as exc:
                            errors.append(f"{path} [{d_name}] cell {cid}: invalid embedded SVG ({exc})")

            if "container=1" in style:
                containers.add(cid)

            if c.attrib.get("vertex") == "1":
                geom = c.find("mxGeometry")
                if geom is None:
                    errors.append(f"{path} [{d_name}] vertex {cid}: missing mxGeometry")
                    continue
                x = float(geom.attrib.get("x", 0))
                y = float(geom.attrib.get("y", 0))
                w = float(geom.attrib.get("width", 0))
                h = float(geom.attrib.get("height", 0))
                parent = c.attrib.get("parent", "1")
                vertices[cid] = (parent, x, y, w, h)
            elif c.attrib.get("edge") == "1":
                src = c.attrib.get("source", "")
                tgt = c.attrib.get("target", "")
                pts: List[Tuple[float, float]] = []
                geom = c.find("mxGeometry")
                if geom is not None:
                    arr = geom.find("Array")
                    if arr is not None:
                        for pt in arr.findall("mxPoint"):
                            pts.append((float(pt.attrib.get("x", 0)), float(pt.attrib.get("y", 0))))
                edges.append((cid, src, tgt, pts))

        # Helper: compute absolute coordinates & ancestor chain
        abs_coords: Dict[str, Tuple[float, float, float, float]] = {}
        ancestors: Dict[str, set] = {}

        def get_abs_and_anc(vid: str) -> Tuple[float, float, float, float, set]:
            if vid in abs_coords:
                ax, ay, aw, ah = abs_coords[vid]
                return ax, ay, aw, ah, ancestors[vid]
            parent, x, y, w, h = vertices[vid]
            if parent in vertices:
                px, py, _, _, p_anc = get_abs_and_anc(parent)
                ax, ay = px + x, py + y
                anc = p_anc | {parent}
            else:
                ax, ay = x, y
                anc = set()
            abs_coords[vid] = (ax, ay, w, h)
            ancestors[vid] = anc
            return ax, ay, w, h, anc

        for vid in vertices:
            get_abs_and_anc(vid)

        # Check orphan edges and ensure waypoints do not land inside any non-container card
        for eid, src, tgt, pts in edges:
            if src not in vertices or tgt not in vertices:
                errors.append(f"{path} [{d_name}] edge {eid}: orphan endpoint (source={src}, target={tgt})")
            for wx, wy in pts:
                for vid, (ax, ay, aw, ah) in abs_coords.items():
                    if vid in containers:
                        continue
                    if ax < wx < (ax + aw) and ay < wy < (ay + ah):
                        errors.append(
                            f"{path} [{d_name}] edge {eid} waypoint ({wx},{wy}) lands inside card {vid}"
                        )

        # Check strict parent-child containment
        for cid, (parent, x, y, w, h) in vertices.items():
            if parent in vertices:
                _, _, _, pw, ph = vertices[parent]
                if x < 0 or y < 0 or (x + w) > pw or (y + h) > ph:
                    errors.append(
                        f"{path} [{d_name}] child {cid} ({x},{y},{w}x{h}) exceeds parent {parent} ({pw}x{ph})"
                    )

        # Check sibling overlaps AND global non-ancestor overlaps
        vids = list(vertices.keys())
        for i in range(len(vids)):
            id_a = vids[i]
            ax, ay, aw, ah = abs_coords[id_a]
            anc_a = ancestors[id_a]
            for j in range(i + 1, len(vids)):
                id_b = vids[j]
                if id_a in ancestors[id_b] or id_b in anc_a:
                    continue
                bx, by, bw, bh = abs_coords[id_b]
                ox = min(ax + aw, bx + bw) - max(ax, bx)
                oy = min(ay + ah, by + bh) - max(ay, by)
                if ox > 0 and oy > 0:
                    errors.append(
                        f"{path} [{d_name}] non-ancestor overlap: "
                        f"{id_a} and {id_b} overlap by {ox:.1f}x{oy:.1f}px"
                    )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Build & validate Cross-Cloud FinOps Draw.io diagrams.")
    parser.add_argument("--validate", action="store_true", help="Run strict XML and geometry validation checks.")
    args = parser.parse_args()

    generated = generate_all()
    for p in generated:
        print(f"Generated: {os.path.relpath(p, DIAGRAMS_DIR)}")

    if args.validate:
        all_errors: List[str] = []
        for p in generated:
            expected = 5 if p.endswith("finops-cross-cloud-pipeline-series.drawio") else 1
            all_errors.extend(validate_drawio_file(p, expected))
        if all_errors:
            print("\nVALIDATION FAILED:")
            for err in all_errors:
                print(f"  - {err}")
            return 1
        print(f"\nVALIDATION PASSED: {len(generated)} files checked, 0 errors, 0 overlaps, 0 orphan edges.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
