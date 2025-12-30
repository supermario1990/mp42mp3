import os
import argparse
from pathlib import Path
from moviepy import *


def find_mp4_files(input_dir):
    mp4_files = []
    input_path = Path(input_dir)
    
    for file_path in input_path.rglob('*.mp4'):
        mp4_files.append(file_path)
    
    return mp4_files


def convert_mp4_to_mp3(input_file, output_file):
    try:
        video = VideoFileClip(str(input_file))
        audio = video.audio
        
        output_file.parent.mkdir(parents=True, exist_ok=True)
        audio.write_audiofile(str(output_file))
        
        audio.close()
        video.close()
        
        return True
    except Exception as e:
        print(f"转换失败: {input_file} -> {output_file}")
        print(f"错误信息: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description='将指定文件夹下的 mp4 文件转为 mp3 文件')
    parser.add_argument('input_dir', help='输入目录，包含 mp4 文件')
    parser.add_argument('output_dir', help='输出目录，mp3 文件将保持与输入相同的目录结构')
    
    args = parser.parse_args()
    
    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)
    
    if not input_dir.exists():
        print(f"输入目录不存在: {input_dir}")
        return
    
    print(f"扫描目录: {input_dir}")
    mp4_files = find_mp4_files(input_dir)
    
    if not mp4_files:
        print("未找到 mp4 文件")
        return
    
    print(f"找到 {len(mp4_files)} 个 mp4 文件")
    
    success_count = 0
    fail_count = 0
    
    for mp4_file in mp4_files:
        relative_path = mp4_file.relative_to(input_dir)
        mp3_file = output_dir / relative_path.with_suffix('.mp3')
        
        print(f"转换: {relative_path}")
        
        if convert_mp4_to_mp3(mp4_file, mp3_file):
            success_count += 1
            print(f"成功: {mp3_file}")
        else:
            fail_count += 1
    
    print(f"\n转换完成: 成功 {success_count} 个, 失败 {fail_count} 个")


if __name__ == '__main__':
    main()
