#!/usr/bin/env python
import sys
import warnings
import os
from datetime import datetime

from description.crew import CoverSongDescriptionGenerator

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def get_user_inputs():
    """
    Get song name and other details from user input.
    """
    print("🎵 Cover Song YouTube Description Generator 🎵")
    print("=" * 50)
    
    # Ask if user wants single or multiple songs
    mode = input("Process (s)ingle song or (m)ultiple songs? (s/m): ").strip().lower()
    
    if mode == 'm' or mode == 'multiple':
        return get_multiple_songs_input()
    else:
        return get_single_song_input()

def get_single_song_input():
    """
    Get single song input from user.
    """
    print("\n📝 Single Song Mode")
    print("-" * 20)
    
    # Get song name from user
    song_name = input("Enter the song name (e.g., 'Dil Dooba', 'Tum Hi Ho'): ").strip()
    
    if not song_name:
        print("⚠️  Song name cannot be empty. Using default: 'Dil Dooba'")
        song_name = "Dil Dooba"
    
    # Optional: Ask if they want to change artist names
    change_artists = input("\nUse default artists (Ryan Dsouza & Diganth Jagadish)? (y/n): ").strip().lower()
    
    if change_artists == 'n' or change_artists == 'no':
        cover_artist = input("Enter cover artist name: ").strip() or "Ryan Dsouza"
        guitarist = input("Enter guitarist name: ").strip() or "Diganth Jagadish"
    else:
        cover_artist = "Ryan Dsouza"
        guitarist = "Diganth Jagadish"
    
    return [(song_name, cover_artist, guitarist)]

def get_multiple_songs_input():
    """
    Get multiple songs input from user with various format options.
    """
    print("\n📝 Multiple Songs Mode")
    print("-" * 25)
    print("Choose input method:")
    print("1. Type songs one by one")
    print("2. Enter comma-separated list")
    print("3. Load from text file")
    
    choice = input("Select option (1/2/3): ").strip()
    
    songs = []
    
    if choice == "1":
        songs = get_songs_one_by_one()
    elif choice == "2":
        songs = get_songs_from_list()
    elif choice == "3":
        songs = get_songs_from_file()
    else:
        print("⚠️  Invalid choice. Using one-by-one method.")
        songs = get_songs_one_by_one()
    
    # Ask for default artists for all songs
    change_artists = input(f"\nUse default artists (Ryan Dsouza & Diganth Jagadish) for all {len(songs)} songs? (y/n): ").strip().lower()
    
    if change_artists == 'n' or change_artists == 'no':
        cover_artist = input("Enter cover artist name: ").strip() or "Ryan Dsouza"
        guitarist = input("Enter guitarist name: ").strip() or "Diganth Jagadish"
    else:
        cover_artist = "Ryan Dsouza"
        guitarist = "Diganth Jagadish"
    
    # Apply artists to all songs
    return [(song, cover_artist, guitarist) for song in songs]

def get_songs_one_by_one():
    """
    Get songs by asking user to enter them one by one.
    """
    print("\n📋 Enter songs one by one (press Enter with empty line to finish):")
    songs = []
    count = 1
    
    while True:
        song = input(f"Song {count}: ").strip()
        if not song:
            break
        songs.append(song)
        count += 1
    
    if not songs:
        print("⚠️  No songs entered. Using default: 'Dil Dooba'")
        songs = ["Dil Dooba"]
    
    return songs

def get_songs_from_list():
    """
    Get songs from comma-separated input.
    """
    print("\n📋 Enter songs separated by commas:")
    print("Example: Dil Dooba, Tum Hi Ho, Kun Faya Kun")
    
    songs_input = input("Songs: ").strip()
    
    if not songs_input:
        print("⚠️  No songs entered. Using default: 'Dil Dooba'")
        return ["Dil Dooba"]
    
    songs = [song.strip() for song in songs_input.split(',') if song.strip()]
    
    if not songs:
        print("⚠️  No valid songs found. Using default: 'Dil Dooba'")
        return ["Dil Dooba"]
    
    return songs

def get_songs_from_file():
    """
    Get songs from a text file.
    """
    print("\n📋 Load songs from text file:")
    print("File should contain one song per line")
    
    file_path = input("Enter file path (or press Enter for 'songs.txt'): ").strip()
    
    if not file_path:
        file_path = "songs.txt"
    
    try:
        if not os.path.exists(file_path):
            # Create example file if it doesn't exist
            print(f"⚠️  File '{file_path}' not found. Creating example file...")
            with open(file_path, 'w') as f:
                f.write("Dil Dooba\nTum Hi Ho\nKun Faya Kun\n")
            print(f"📄 Created example file '{file_path}' with sample songs.")
            print("You can edit this file and run again, or continue with example songs.")
        
        with open(file_path, 'r') as f:
            songs = [line.strip() for line in f.readlines() if line.strip()]
        
        if not songs:
            print("⚠️  File is empty. Using default: 'Dil Dooba'")
            return ["Dil Dooba"]
        
        print(f"📄 Loaded {len(songs)} songs from '{file_path}'")
        return songs
        
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        print("⚠️  Using default: 'Dil Dooba'")
        return ["Dil Dooba"]

def process_multiple_songs(songs_data):
    """
    Process multiple songs and generate descriptions for each.
    """
    total_songs = len(songs_data)
    print(f"\n🎵 Processing {total_songs} song(s)...")
    print("=" * 50)
    
    results = []
    
    for i, (song_name, cover_artist, guitarist) in enumerate(songs_data, 1):
        print(f"\n📀 Processing {i}/{total_songs}: {song_name}")
        print(f"   Vocalist: {cover_artist}")
        print(f"   Guitarist: {guitarist}")
        print("   ⏳ Generating description...")
        
        try:
            inputs = {
                'song_name': song_name,
                'cover_artist': cover_artist,
                'guitarist': guitarist,
                'current_year': str(datetime.now().year)
            }
            
            result = CoverSongDescriptionGenerator().crew().kickoff(inputs=inputs)
            
            # Save to individual file
            safe_filename = "".join(c for c in song_name if c.isalnum() or c in (' ', '-', '_')).rstrip()
            safe_filename = safe_filename.replace(' ', '_')
            output_file = f"cover_description_{safe_filename}.md"
            
            # The result is already saved to cover_description.md by the task
            # Let's copy it to a specific filename
            if os.path.exists("cover_description.md"):
                with open("cover_description.md", 'r') as f:
                    content = f.read()
                with open(output_file, 'w') as f:
                    f.write(content)
            
            results.append({
                'song': song_name,
                'status': 'success',
                'file': output_file,
                'result': result
            })
            
            print(f"   ✅ Saved to: {output_file}")
            
        except Exception as e:
            print(f"   ❌ Error: {e}")
            results.append({
                'song': song_name,
                'status': 'error',
                'error': str(e)
            })
    
    # Generate summary
    generate_batch_summary(results)
    return results

def generate_batch_summary(results):
    """
    Generate a summary of batch processing results.
    """
    successful = [r for r in results if r['status'] == 'success']
    failed = [r for r in results if r['status'] == 'error']
    
    summary = f"""# Batch Processing Summary
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Results Overview
- Total songs processed: {len(results)}
- Successful: {len(successful)}
- Failed: {len(failed)}

## Successful Descriptions
"""
    
    for result in successful:
        summary += f"- **{result['song']}** → `{result['file']}`\n"
    
    if failed:
        summary += f"\n## Failed Descriptions\n"
        for result in failed:
            summary += f"- **{result['song']}** → Error: {result['error']}\n"
    
    summary += f"\n## Files Generated\n"
    for result in successful:
        summary += f"- `{result['file']}`\n"
    
    # Save summary
    with open("batch_summary.md", 'w') as f:
        f.write(summary)
    
    print(f"\n📊 Batch Summary:")
    print(f"   ✅ Successful: {len(successful)}")
    print(f"   ❌ Failed: {len(failed)}")
    print(f"   📄 Summary saved to: batch_summary.md")

def run():
    """
    Run the crew to generate YouTube description for cover song(s).
    """
    # Get inputs from user (single or multiple)
    songs_data = get_user_inputs()
    
    if len(songs_data) == 1:
        # Single song processing
        song_name, cover_artist, guitarist = songs_data[0]
        
        print(f"\n🎤 Generating description for:")
        print(f"   Song: {song_name}")
        print(f"   Vocalist: {cover_artist}")
        print(f"   Guitarist: {guitarist}")
        print("\n⏳ Processing... This may take a moment.\n")
        
        inputs = {
            'song_name': song_name,
            'cover_artist': cover_artist,
            'guitarist': guitarist,
            'current_year': str(datetime.now().year)
        }
        
        try:
            result = CoverSongDescriptionGenerator().crew().kickoff(inputs=inputs)
            print("\n✅ Description generated successfully!")
            print(f"📄 Saved to: cover_description.md")
            return result
        except Exception as e:
            print(f"\n❌ Error occurred: {e}")
            raise Exception(f"An error occurred while running the crew: {e}")
    else:
        # Multiple songs processing
        return process_multiple_songs(songs_data)

def run_with_defaults():
    """
    Run with default values (for testing/automation).
    """
    inputs = {
        'song_name': 'Dil Dooba',
        'cover_artist': 'Ryan Dsouza',
        'guitarist': 'Diganth Jagadish',
        'current_year': str(datetime.now().year)
    }
    
    try:
        CoverSongDescriptionGenerator().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "song_name": "Dil Dooba",
        "cover_artist": "Ryan Dsouza",
        "guitarist": "Diganth Jagadish",
        'current_year': str(datetime.now().year)
    }
    try:
        CoverSongDescriptionGenerator().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        CoverSongDescriptionGenerator().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "song_name": "Dil Dooba",
        "cover_artist": "Ryan Dsouza",
        "guitarist": "Diganth Jagadish",
        "current_year": str(datetime.now().year)
    }
    
    try:
        CoverSongDescriptionGenerator().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")


def generate_cover_description(song_name: str, cover_artist: str = "Ryan Dsouza", guitarist: str = "Diganth Jagadish"):
    """
    Generate YouTube description for a specific cover song.
    
    Args:
        song_name (str): The name of the original song (can include original artist name)
        cover_artist (str): The name of the cover artist/channel
        guitarist (str): The name of the guitarist collaborator
    """
    inputs = {
        'song_name': song_name,
        'cover_artist': cover_artist,
        'guitarist': guitarist,
        'current_year': str(datetime.now().year)
    }
    
    try:
        result = CoverSongDescriptionGenerator().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while generating cover description for '{song_name}' by '{cover_artist}': {e}")

def batch_from_file(file_path: str, cover_artist: str = "Ryan Dsouza", guitarist: str = "Diganth Jagadish"):
    """
    Process multiple songs from a file.
    
    Args:
        file_path (str): Path to text file containing song names (one per line)
        cover_artist (str): The name of the cover artist/channel
        guitarist (str): The name of the guitarist collaborator
    """
    try:
        with open(file_path, 'r') as f:
            songs = [line.strip() for line in f.readlines() if line.strip()]
        
        songs_data = [(song, cover_artist, guitarist) for song in songs]
        return process_multiple_songs(songs_data)
        
    except Exception as e:
        raise Exception(f"An error occurred while processing batch file '{file_path}': {e}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Command line arguments provided
        if sys.argv[1].endswith('.txt'):
            # Batch processing from file
            file_path = sys.argv[1]
            cover_artist = sys.argv[2] if len(sys.argv) > 2 else "Ryan Dsouza"
            guitarist = sys.argv[3] if len(sys.argv) > 3 else "Diganth Jagadish"
            
            print(f"🎵 Batch processing from file: {file_path}")
            print(f"   Cover Artist: {cover_artist}")
            print(f"   Guitarist: {guitarist}")
            
            batch_from_file(file_path, cover_artist, guitarist)
        else:
            # Single song from command line
            song_name = sys.argv[1]
            cover_artist = sys.argv[2] if len(sys.argv) > 2 else "Ryan Dsouza"
            guitarist = sys.argv[3] if len(sys.argv) > 3 else "Diganth Jagadish"
            
            print(f"🎵 Generating cover song description for:")
            print(f"   Original Song: {song_name}")
            print(f"   Cover Artist: {cover_artist}")
            print(f"   Guitarist: {guitarist}")
            
            generate_cover_description(song_name, cover_artist, guitarist)
    else:
        # Interactive mode - ask user for input
        run()
