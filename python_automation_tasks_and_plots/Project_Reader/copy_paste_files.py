import shutil
import os



def copy_paste_dir(source_directory_location_local, target_directory_location_local):

    parent_directory_location_local = os.getcwd()
    os.chdir(source_directory_location_local)

    file_list_local = os.listdir()
    print(file_list_local)

    for each_file in file_list_local:

        shutil.copy2(each_file, target_directory_location_local)

    os.chdir(parent_directory_location_local)


def trasfer_subject(subject_directory_location_local, target_parent_directory_local):

    parent_directory_location_local = os.getcwd()
    os.chdir(subject_directory_location_local)

    list_directory_names = os.listdir()

    for directory_name in list_directory_names:

        source_directory_location_local = subject_directory_location_local + \
                                          directory_name + \
                                          "/"

        target_directory_location_local = target_parent_directory_local + \
                                          directory_name+ \
                                          "/"

        copy_paste_dir(source_directory_location_local, target_directory_location_local)

    os.chdir(parent_directory_location_local)


def make_whole_dataset(source_parent_directory_local, target_parent_directory_local):

    parent_directory_location_local = os.getcwd()
    os.chdir(source_parent_directory_local)

    list_subject_names = os.listdir()

    for subject in list_subject_names:
        subject_directory_location_local = source_parent_directory_local+\
                                           subject+"/"
        #print junk start
        print("Transfering from : ")
        print(subject_directory_location_local)
        print("Transfering to : ")
        print(target_parent_directory_local)
        print("...............")
        # print junk end

        trasfer_subject(subject_directory_location_local, target_parent_directory_local)

    os.chdir(parent_directory_location_local)

    # print junk start
    print("File Transfer completed")
    print("...............")
    print("...............")
    # print junk end





def main():

    #music make
    source_parent_directory_music = ""
    target_parent_directory_music = ""

    make_whole_dataset(source_parent_directory_music, target_parent_directory_music)

    #welch make
    source_parent_directory_welch = ""
    target_parent_directory_welch = ""
    make_whole_dataset(source_parent_directory_welch, target_parent_directory_welch)

def main_2():
    # music_augmented make
    source_parent_directory_music = ""
    target_parent_directory_music = ""

    make_whole_dataset(source_parent_directory_music, target_parent_directory_music)
#main()

main_2()




"""
src_file = ""

target_dir_neg = ""
target_dir_neu = ""
target_dir_pos = ""
"""




"""

{'': 
'', 

'': 
'', 

'': 
''}

"""

"""
    source_dir = ""
    target_dir_neg = ""

    current_dir = os.getcwd()
    print(current_dir)

    copy_paste_dir(source_dir, target_dir_neg)

    current_dir = os.getcwd()
    print(current_dir)
"""

"""
    subject_directory_location = ""
    target_parent_directory = ""
    copy_paste_subject(subject_directory_location, target_parent_directory)
"""

