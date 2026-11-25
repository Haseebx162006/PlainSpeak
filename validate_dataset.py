#!/usr/bin/env python3
"""
Senior Data Production Quality Assurance (QA) Inspector for PlainSpeak
Verifies schema validity, 5-point contract compliance, token statistics,
and semantic distribution.
"""

import json
import os
import re

DATASET_FILE = "/run/media/haseeb-ahmad/Personal Data/Decoded/plainspeak_dataset_1000.jsonl"

def inspect():
    print(f"🔍 Starting Data QA Audit on: {DATASET_FILE}\n" + "="*60)
    
    total = 0
    scam_count = 0
    legit_count = 0
    missing_keys = 0
    schema_errors = 0
    input_word_counts = []
    output_word_counts = []
    
    required_tags = [
        "🔎 یہ کیا ہے",
        "💰 رقم",
        "📅 آخری تاریخ",
        "✅ کیا کرنا ہے",
        "دھوکہ چیک"
    ]

    with open(DATASET_FILE, "r", encoding="utf-8") as f:
        for idx, line in enumerate(f, 1):
            total += 1
            try:
                data = json.loads(line)
            except Exception as e:
                print(f"❌ Syntax Error at line {idx}: {e}")
                schema_errors += 1
                continue
                
            messages = data.get("messages", [])
            if len(messages) != 3:
                schema_errors += 1
                continue
                
            sys_msg, user_msg, asst_msg = messages[0], messages[1], messages[2]
            
            if sys_msg["role"] != "system" or user_msg["role"] != "user" or asst_msg["role"] != "assistant":
                schema_errors += 1
                
            u_content = user_msg["content"]
            a_content = asst_msg["content"]
            
            input_word_counts.append(len(u_content.split()))
            output_word_counts.append(len(a_content.split()))
            
            # Check 5-point contract
            for tag in required_tags:
                if tag not in a_content:
                    print(f"⚠️ Missing tag '{tag}' at sample #{idx}")
                    missing_keys += 1
                    
            if "⚠️" in a_content and "دھوکہ" in a_content:
                scam_count += 1
            else:
                legit_count += 1

    print(f"📊 QA AUDIT SUMMARY REPORT:")
    print(f"   • Total Samples:           {total}")
    print(f"   • Schema / JSON Errors:    {schema_errors}")
    print(f"   • 5-Point Contract Flaws:  {missing_keys}")
    print(f"   • Scam / Threat Cases:     {scam_count} ({scam_count/total*100:.1f}%)")
    print(f"   • Authentic / Normal Cases:{legit_count} ({legit_count/total*100:.1f}%)")
    print(f"   • Avg User Input Length:   {sum(input_word_counts)/len(input_word_counts):.1f} words")
    print(f"   • Avg Assistant Explanation:{sum(output_word_counts)/len(output_word_counts):.1f} words")
    print("="*60)
    
    if schema_errors == 0 and missing_keys == 0 and 200 <= scam_count <= 300:
        print("🎯 STATUS: PASSED! Dataset meets Senior Data Production Engineer standards.")
    else:
        print("❌ STATUS: Review needed.")

if __name__ == "__main__":
    inspect()
