#!/usr/bin/env python3
"""
处理同业存单 Excel 数据，提取系统重要性银行数据
"""

import openpyxl
import os
import sys
from collections import defaultdict

SYS_BANKS = ["工商", "农业", "中国", "建设", "交通", "邮储", "招商", "浦发", "中信", "兴业",
             "光大", "华夏", "民生", "平安", "宁波", "江苏", "北京", "南京", "广发", "浙商", "上海"]

def process_cd_excel(filepath, period="1Y"):
    wb = openpyxl.load_workbook(filepath)
    ws = wb.active
    cd_data = defaultdict(list)
    
    for row_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
        if row_idx == 1:
            continue
        short_name = str(row[1]) if row[1] else ''
        period_val = str(row[4]) if row[4] else ''
        try:
            rate = float(row[7]) if row[7] and str(row[7]) not in ['--', 'N/A'] else 0
        except:
            rate = 0
        
        if '1' not in period_val or '年' not in period_val:
            continue
        
        for b in SYS_BANKS:
            if b in short_name:
                cd_data[b + '银行'].append(rate)
                break
    
    return cd_data

def display_results(cd_data):
    print("=" * 100)
    print("📊 系统重要性银行 1Y 同业存单价格")
    print("=" * 100)
    print()
    print(f"{'银行':<12} | {'平均利率 (%)':>12} | {'最低 (%)':>10} | {'最高 (%)':>10} | {'笔数':>8}")
    print("-" * 100)
    
    bank_stats = []
    for bank, rates in cd_data.items():
        valid = [r for r in rates if r > 0]
        if valid:
            bank_stats.append({
                'bank': bank, 'avg': sum(valid)/len(valid),
                'min': min(valid), 'max': max(valid), 'count': len(valid)
            })
    
    bank_stats.sort(key=lambda x: x['avg'])
    for s in bank_stats:
        print(f"{s['bank']:<12} | {s['avg']:>12.4f} | {s['min']:>10.4f} | {s['max']:>10.4f} | {s['count']:>8}")
    
    print("-" * 100)
    all_rates = [r for rates in cd_data.values() for r in rates if r > 0]
    if all_rates:
        print(f"\n所有系统重要性银行平均：{sum(all_rates)/len(all_rates):.4f}% ({len(all_rates)}笔)")
    print()

if __name__ == "__main__":
    if len(sys.argv) >= 2:
        data = process_cd_excel(sys.argv[1])
        display_results(data)
    else:
        print("用法：python process_excel.py <Excel 文件路径>")
