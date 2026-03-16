#!/usr/bin/env python3
"""Echo with escape sequences and formatting."""
import argparse,sys
def main():
    p=argparse.ArgumentParser();p.add_argument("text",nargs="*");p.add_argument("-n",action="store_true");p.add_argument("-e",action="store_true")
    a=p.parse_args();text=" ".join(a.text)
    if a.e: text=text.encode().decode("unicode_escape")
    print(text,end="" if a.n else "\n")
if __name__=="__main__": main()
