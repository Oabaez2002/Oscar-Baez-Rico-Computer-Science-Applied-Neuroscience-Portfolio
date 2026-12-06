// Oscar A. Baez Rico — Undergraduate Computer Science coursework
// Original implementation; comments and formatting condensed for publication.
#include<iostream>
#include"DynamicSet.h"
#include"ArrayStack.h"
#include<fstream>
#include<string>
using namespace std;
void readFile(DynamicSet<string> &setValidTags, DynamicSet<string> &setSelfClosingTags, string filename)
{
    ifstream file;
    file.open(filename);
    string line;
    if (file)
    {
        cout <<"The "<< filename <<" file is open " << endl;
    }
    else if (!file)
    {
        cout<<"The "<< filename <<" file is open " << endl;
    }
    if(file.is_open())
    {
        while(getline(file, line))
        {
            if(file == "tags.txt")
            {
                setValidTags.add(line);
            }
            else if (file == "selfClosingTags.txt")
            {
                setSelfClosingTags.add(line);
            }
        }
        file.close();
    }
}
void validateHTML(string filename, DynamicSet<string> &setValidTags, DynamicSet<string> &setSelfClosingTags)
{
    ifstream htmlFile;
    htmlFile.open(filename);
    string line;
    ArrayStack<string> stackTrackNestedTags;
    int line_counter= 0;
    bool isValid = true;
    if (htmlFile)
    {
        cout <<"The "<< filename <<" file is open " << endl;
    }
    else if (!htmlFile)
    {
        cout<<"The "<< filename <<" file is open " << endl;
    }
    if(htmlFile.is_open())
    {
        while(getline(htmlFile, line))
        {
            line_counter++;
            while(line[0] == ' ')
            {
                line.erase(0, 1);
            }
            if(line_counter == 1)
            {
                if(line != "<!DOCTYPE html>")
                {
                    isValid = false;
                    cout << "Error on line " << line_counter << ": DOCTYPE is missing." << endl;
                    break;
                }
            }
            else if(line.find("<") != string::npos)
            {
                int posStart = line.find("<");
                int posEnd = line.find(">");
                string tagName = line.substr(posStart + 1, posEnd - posStart - 1);
                bool hasAttributes = false;
                if(tagName.find(" ") != string::npos)
                {
                    hasAttributes = true;
                    tagName = tagName.substr(0, tagName.find(" "));
                }
                else if(tagName[0] == '/')
                {
                }				{
                    if(tagName.find("/") != string::npos)
                    {
                        isValid = false;
                        cout << "Error on line " << line_counter << ": End tag " << tagName << endl;
                        break;
                    }
                    else if(stackTrackNestedTags.isEmpty())
                    {
                        isValid = false;
                        cout << "Error on line " << line_counter << ": Mismatching closing tag " << tagName << endl;
                        break;
                    }
                    string topTag = stackTrackNestedTags.top();
                    if(tagName.substr(1) != topTag)
                    {
                        isValid = false;
                        cout << "Error on line " << line_counter << ": Mismatching closing tag " << tagName << endl;
                        break;
                    }
                    else
                    {
                        stackTrackNestedTags.pop();
                    }
                    if(!setValidTags.isElement(tagName))
                    {
                        isValid = false;
                        cout << "Error on line " << line_counter<< ": Invalid tag " << tagName << endl;
                        break;
                    }
                    else if(setSelfClosingTags.isElement(tagName))
                    {
                        if(hasAttributes == false)
                        {
                            isValid = false;
                            cout << "Error on line " << line_counter << ": Self-closing tag " << tagName << endl;
                            break;
                        }
                        else
                        stackTrackNestedTags.push(tagName);
                    }
                }
            }
            if(!stackTrackNestedTags.isEmpty())
            {
                isValid = false;
                cout << "Error: Unclosed tag " << stackTrackNestedTags.top() << endl;
            }
            if(isValid == true)
            {
                cout << "HTML is valid" << endl;
            }
            htmlFile.close();
        }
    }
}
int main()
{
    DynamicSet<string> setValidTags;
    DynamicSet<string> setSelfClosingTags;
    cout<<"Text File Status ( opened or not ): "<<endl;
    cout<<endl;
    readFile(setValidTags, setSelfClosingTags, "tags.txt");
    readFile(setValidTags, setSelfClosingTags, "selfClosingTags.txt");
    if(setSelfClosingTags.isSubset(setValidTags) == 1)
    {
        cout<<"The self-closing tags are also inside tags.txt file: "<<endl;
    }
    else if (!setSelfClosingTags.isSubset(setValidTags) == 1)
    {
        throw "The self-closing tags are not inside tags.txt file: ";
    }
    cout<<endl;
    cout<<"Checking HTML files: "<<endl;
    cout<<endl;
    cout<<"File 1: "<<endl;
    validateHTML("invalid1.html", setValidTags, setSelfClosingTags);
    cout<<endl;
    cout<<"File 2: "<<endl;
    validateHTML("invalid2.html", setValidTags, setSelfClosingTags);
    cout<<endl;
    cout<<"File 3: "<<endl;
    validateHTML("invalid3.html", setValidTags, setSelfClosingTags);
    cout<<endl;
    cout<<"File 4: "<<endl;
    validateHTML("invalid4.html", setValidTags, setSelfClosingTags);
    cout<<endl;
    cout<<"File 5: "<<endl;
    validateHTML("valid.html", setValidTags, setSelfClosingTags);
    cout<<endl;
    return 0;
}
