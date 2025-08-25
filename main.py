import os

# TODO: Get CWD when script is run in terminal.
# TODO: Collect a list of all files in CWD (including recursive for nested directories)
# TODO: Sort all files by file type, only tracking images and video.
# TODO: Group all files of the same type (video, image) by size.


image_formats = {
    # Very common
    ".jpg", ".jpeg", ".png", ".gif", ".bmp",
    ".tiff", ".tif", ".webp", ".heic", ".heif", ".svg",

    # Less common / legacy / specialized
    ".ico",   # Windows icons
    ".cur",   # Cursor images
    ".jp2", ".j2k", ".jpf",  # JPEG 2000
    ".raw", ".dng", ".cr2", ".nef", ".arw", ".orf", ".rw2",  # Camera RAWs
    ".hdr", ".exr",  # High dynamic range images
}

video_formats = {
    # Very common
    ".mp4", ".mov", ".avi", ".mkv", ".flv",
    ".wmv", ".webm", ".mpeg", ".mpg", ".3gp",

    # Less common / legacy / specialized
    ".m4v",  # Apple variant of MP4
    ".mts", ".m2ts",  # AVCHD camcorder files
    ".vob",  # DVD video
    ".ogv",  # Ogg Video
    ".f4v", ".f4p", ".f4a", ".f4b",  # Flash video variants
    ".ts",  # Transport Stream (broadcasts, Blu-ray)
    ".mxf",  # Professional video containers
    ".amv",  # Anime Music Video format (portable players)
}

def get_items_from_dir():
    # hardcoded to the test_media folder. This will need to change for the live version.
    print("Getting items from directory...") # maybe add what directory it is being run on, or add that to the final confirmation (or both).
    media_items = os.listdir("tests/test_media")
    media_items.sort() # sorted so all of the same file formats are next to each other

    print(f"Items collected and added to list. Number of items: {len(media_items)}")
    return media_items

def count_media(media_list):
    image_count = 0
    video_count = 0
    other_count = 0
    excluded_files = []
    for file in media_list:
        # print(file[-5:])
        extension = os.path.splitext(file)[1].lower()
        if extension in image_formats:
            image_count += 1
        elif extension in video_formats:
            video_count += 1
        else:
            # maybe log these files somewhere so we know what didn't get caught
            other_count += 1
            excluded_files.append(file)
            log_results(excluded_files)
        


    print(f"All items counted. \nImages: {image_count}\nVideos: {video_count}\nOther files: {other_count}")
    if len(excluded_files) < 50:
        print("The following items were excluded:")
        for file in excluded_files:
            print(file)


# Logging information for each run.
def log_results(excluded_files):
    log_file = open("results.txt", "w")
    for item in excluded_files:
        log_file.write(f"{item}\n")
    log_file.close()

def main():
    media_list = get_items_from_dir()
    count_media(media_list)


if __name__ == "__main__":
    main()
