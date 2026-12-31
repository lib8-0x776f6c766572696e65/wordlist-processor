from pathlib import Path
import re

def deduplicate_single_wordlist(input_path, output_path) -> :
    if input_path.is_dir():
        files = input_path.glob('*.txt')
        for wordlist in files:
            filename = wordlist.name
            print(f'Processing wordlist: {filename}')
            dedupe_set = handle_wordlists(wordlist)
            print(f'Writing deduped {filename} to {output_path / filename}\n')
            with open(output_path / filename, 'w', encoding='utf-8') as f:
                f.write('\n'.join(dedupe_set))
            
    elif input_path.is_file():
        file = input_path
        filename = file.name
        print(f'Processing {filename}\n')
        dedupe_set = handle_wordlists(file)
        print(f'Writing deduped {filename} to {output_path / filename}\n')

        with open(output_path / filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(dedupe_set))
    else:
        raise Exception(f'The input_path provided is not a file or directory, exiting.')

def handle_wordlists(file_or_dir_path):
    dedupe_set = set()
    if file_or_dir_path.is_dir():
        files = input_path.glob('*.txt')
        for wordlist in files:
            with open(wordlist, 'rb') as file:
                for line in file:
                    line_string = str(line)
                    line_string = re.sub(r"^b'", '', line_string)
                    line_string = re.sub(r"\\n'", '', line_string)
                    line_string = line_string.strip()
                    line_string = re.sub(r'^[0-9] ', '', line_string)
                    dedupe_set.add(line_string)
    # Single wordlist mode
    elif file_or_dir_path.is_file():
        with open(file_or_dir_path, 'rb') as file:
            for line in file:
                line_string = str(line)
                line_string = re.sub(r"^b'", '', line_string)
                line_string = re.sub(r"\\n'", '', line_string)
                line_string = line_string.strip()
                line_string = re.sub(r'^[0-9] ', '', line_string)
                dedupe_set.add(line_string)
    return dedupe_set

def combine_wordlist(input_path:, output_path:):
    if input_path.is_dir():
        print(f'Combining and deduplicating lists from {input_path}\n')
        deduped_combined_list = handle_wordlists(input_path)
        print(f'Writing combined wordlist out to {output_path / "combined_wordlist.txt"}\n')
        with open(output_path / 'combined_wordlist.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(deduped_combined_list))
    else:
        raise Exception(f'input_path value was not a directory with text files. Exiting.')



if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=
    '''
    Inputs a wordlist file, or directory of wordlist files (in .txt format) and 
    returns deduplicated copies (defaults is saving to a subdirectory of current working directory)
    '''
    )
    parser.add_argument('mode', choices=['dedupe', 'combine'], help='Mode toggle: "dedupe" to remove duplicates from individual lists, "combine" to take all wordlists and merge and deduplicate')
    parser.add_argument('input_path', help='Path to file or directory')
    parser.add_argument('-o', '--output_path', help='Output directory path; default is /output]')

    args = parser.parse_args()

    input_path = Path(args.input_path)

    if args.output_path:
        output_path = Path(args.output_path)
    else: 
        cwd = Path.cwd()
        output_path = cwd / 'output'


    # create subdirectory
    if not output_path.exists():
        print(f'Creating output directory {output_path}.\n')
        output_path.mkdir()
    else:
        print(f'Output directory, {output_path} already exists.\n')

    # call the correct function
    if args.mode == 'dedupe':
        print(f'Deduplicate called for {input_path}\n')
        dedupe_individual_wordlists(input_path, output_path)
    elif args.mode == 'combine':
        print(f'Combine called for {input_path}\n')
        combine_wordlists(input_path, output_path)
