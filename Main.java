//Author: Derek Leedberg
//Purpose: File organizer for my desktop

import java.util.*;
import java.io.File;                        // For working with files/folders
import java.io.IOException;                 // For handling exceptions when moving files
import java.nio.file.Files;                 // For moving files
import java.nio.file.Path;                  // For file paths
import java.nio.file.Paths;                 // For creating paths easily
import java.nio.file.StandardCopyOption;    // For overwrite/replace when moving
import java.util.HashMap;                   // For mapping extensions to categories
import java.util.Map;                       // For the Map interface


public class Main {
    public static void main(String[] args) throws IOException {

        //Create Hashmap for categories
        Map<String, String[]> categories = new HashMap<>();

        //Put categories into hashmap
        categories.put("Images", new String[]{".jpg", ".jpeg", ".png", ".gif"});
        categories.put("Documents", new String[]{".pdf", ".docx", ".txt", ".xlsx"});
        categories.put("Music", new String[]{".mp3", ".wav"});
        categories.put("Videos", new String[]{".mp4", ".avi"});
        categories.put("Archives", new String[]{".zip", ".rar"});
        categories.put("Installers", new String[]{".exe", ".msi"});

        //create the folders for sorting into
        folderMaker("Images");
        folderMaker("Documents");
        folderMaker("Music");
        folderMaker("Videos");
        folderMaker("Compressed");
        folderMaker("Installers");

        //choose which folder to organize
        File folder = new File("C:\\Users\\gents\\Downloads");

        //list all files
        File[] files = folder.listFiles();

        //iterate through files array to see all files
        for (File file : files) {
            String filename = file.getName();
            Path sourcePath = file.toPath();

            //if file is image
            if (filename.endsWith(".jpg") || filename.endsWith(".jpeg") || filename.endsWith(".png") || filename.endsWith(".gif")) {
                //move file to images folder
                Path targetPath = Paths.get("C:\\Users\\gents\\Downloads\\Images");
                Files.move(sourcePath, targetPath, StandardCopyOption.REPLACE_EXISTING);
            }
            //if file is document
            else if (filename.endsWith(".pdf") || filename.endsWith(".docx")  || filename.endsWith(".txt") || filename.endsWith(".xlsx")) {
                // move file to documents folder
                Path targetPath = Paths.get("C:\\Users\\gents\\Downloads\\Documents", filename);
                Files.move(sourcePath, targetPath, StandardCopyOption.REPLACE_EXISTING);
            }
            //if file is music
            else if (filename.endsWith(".mp3") || filename.endsWith(".wav")){
                //move file to music folder
                Path targetPath = Paths.get("C:\\Users\\gents\\Downloads\\Music", filename);
                Files.move(sourcePath, targetPath, StandardCopyOption.REPLACE_EXISTING);
            }
            //if file is video
            else if (filename.endsWith(".mp4") || filename.endsWith(".avi")){
                //move file to videos folder
                Path targetPath = Paths.get("C:\\Users\\gents\\Downloads\\Videos", filename);
                Files.move(sourcePath, targetPath, StandardCopyOption.REPLACE_EXISTING);
            }
            //if file is compressed
            else if (filename.endsWith(".zip") || filename.endsWith(".rar")){
                //move file to compressed folder
                Path targetPath = Paths.get("C:\\Users\\gents\\Downloads\\Compressed", filename);
                Files.move(sourcePath, targetPath, StandardCopyOption.REPLACE_EXISTING);
            }
            //if file is installer
            else if (filename.endsWith(".exe") || filename.endsWith(".msi")){
                //move file to installer folder
                Path targetPath = Paths.get("C:\\Users\\gents\\Downloads\\Installers", filename);
                Files.move(sourcePath, targetPath, StandardCopyOption.REPLACE_EXISTING);
            }
        }
    }
    public static void folderMaker(String fileType) {
        String folderPath = "C:\\Users\\gents\\Downloads" + "\\" + fileType;
        File newFolder = new File(folderPath);

        if (newFolder.mkdir()) {System.out.println("Folder created successfully: " + folderPath);}
        else {System.out.println("Failed to create folder or it already exists: " + folderPath);}
    }
}