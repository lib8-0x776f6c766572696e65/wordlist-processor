from pathlib import Path
import re

def deduplicateSingleWordlist(inputPath, outputPath) -> :
    if inputPath.is_dir():
        files = inputPath.glob('*.txt')
        for wordlist in files:
            filename = wordlist.name
            print(f'Processing wordlist: {filename}')
            deduplicatedSet = handleWordlists(wordlist)
            print(f'Writing deduped {filename} to {outputPath / filename}\n')
            with open(outputPath / filename, 'w', encoding='utf-8') as f:
                f.write('\n'.join(deduplicatedSet))
            
    elif inputPath.is_file():
        file = inputPath
        filename = file.name
        print(f'Processing {filename}\n')
        deduplicatedSet = handleWordlists(file)
        print(f'Writing deduped {filename} to {outputPath / filename}\n')

        with open(outputPath / filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(deduplicatedSet))
    else:
        raise Exception(f'The inputPath provided is not a file or directory, exiting.')

def handleWordlists(fileDirPAth):
    deduplicatedSet = set()
    if fileDirPAth.is_dir():
        files = inputPath.glob('*.txt')
        for wordlist in files:
            with open(wordlist, 'rb') as file:
                for line in file:
                    lineString = str(line)
                    lineString = re.sub(r"^b'", '', lineString)
                    lineString = re.sub(r"\\n'", '', lineString)
                    lineString = lineString.strip()
                    lineString = re.sub(r'^[0-9] ', '', lineString)
                    deduplicatedSet.add(lineString)
    # Single wordlist mode
    elif fileDirPAth.is_file():
        with open(fileDirPAth, 'rb') as file:
            for line in file:
                lineString = str(line)
                lineString = re.sub(r"^b'", '', lineString)
                lineString = re.sub(r"\\n'", '', lineString)
                lineString = lineString.strip()
                lineString = re.sub(r'^[0-9] ', '', lineString)
                deduplicatedSet.add(lineString)
    return deduplicatedSet

def combineWordlists(inputPath:, outputPath:):
    if inputPath.is_dir():
        print(f'Combining and deduplicating lists from {inputPath}\n')
        deduped_combined_list = handleWordlists(inputPath)
        print(f'Writing combined wordlist out to {outputPath / "combined_wordlist.txt"}\n')
        with open(outputPath / 'combined_wordlist.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(deduped_combined_list))
    else:
        raise Exception(f'inputPath value was not a directory with text files. Exiting.')



if __name__ == "__main__":

    # add your input path
    inputPath = Path('inputpathhere')
    # and your output path
    outputPath = Path('outputpathhere)



    # create subdirectory
    if not outputPath.exists():
        outputPath.mkdir()
    else:
        print(f'Output directory, {outputPath} already exists.\n')
    # uncomment combineWordlists to use that function, defaults to a single wordlist 
    deduplicateSingleWordlist(inputPath, outputPath)
    # combineWordlists(inputPath, outputPath)
