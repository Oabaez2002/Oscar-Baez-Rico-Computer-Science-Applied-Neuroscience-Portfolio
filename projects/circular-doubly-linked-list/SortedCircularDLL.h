// Oscar A. Baez Rico — Undergraduate Computer Science coursework
// Original implementation; comments and formatting condensed for publication.
#ifndef SORTEDCIRCULARDLL_H
#define SOETEDCIRCULARDLL_H
#include "ListADT.h"
#include <iostream>
using namespace std;
template <class Type>
struct nodeType
{
    Type data;
    nodeType *next;
    nodeType *prev;
};
template <class Type>
class SortedCircularDLL: public ListADT<Type>
{
    template <class T>
    friend std::ostream& operator<<(std::ostream& os, const SortedCircularDLL<T>& List);
    public:
    SortedCircularDLL();
    SortedCircularDLL(const SortedCircularDLL<Type>&);
    const SortedCircularDLL<Type>& operator=(const SortedCircularDLL<Type>&);
    ~SortedCircularDLL();
    void add(const Type&);
    void clear();
    void addAt(int, const Type&);
    bool remove(const Type&);
    bool removeAt(int);
    int removeAll(const Type&);
    Type getAt(int) const;
    void setAt(int, const Type&);
    Type getFirst() const;
    Type getLast() const;
    int firstIndex(const Type&) const;
    int lastIndex(const Type&) const;
    int count(const Type&) const;
    void printReverse();
    private:
    nodeType<Type> *head;
    void copyList(const SortedCircularDLL<Type>&);
};
template <class Type>
SortedCircularDLL<Type>::SortedCircularDLL()
{
    head = new nodeType<Type>;
    head->next = head;
    head->prev = head;
    head->data = 0;
    this->currentSize = 0;
}
template <class Type>
SortedCircularDLL<Type>::SortedCircularDLL(const SortedCircularDLL<Type>& OtherList)
{
    head = new nodeType<Type>;
    head->next = head;
    head->prev = head;
    head->data = 0;
    copyList(OtherList);
    this->currentSize = 0;
}
template <class Type>
SortedCircularDLL<Type>::~SortedCircularDLL()
{
    clear();
    delete head;
}
template <class Type>
void SortedCircularDLL<Type>::copyList(const SortedCircularDLL<Type>& OtherList)
{    nodeType<Type>* NewNode ;
    nodeType<Type>* currentNode = OtherList.head;
    nodeType<Type>* OriginalHead = head;
    nodeType<Type>* HeadNode = this->head;
    if(!this->isEmpty())
    {
        clear();
    }
    currentNode = currentNode->next;
    while (currentNode != OtherList.head )
    {
        NewNode = new nodeType<Type>;
        NewNode->data = currentNode->data;
        NewNode->next = HeadNode;
        HeadNode->prev = NewNode;
        OriginalHead->next = NewNode;
        NewNode->prev = OriginalHead;
        OriginalHead = OriginalHead->next;
        currentNode = currentNode->next;
    }
    this->currentSize = OtherList.currentSize;
}
template <class Type>
void SortedCircularDLL<Type>::clear()
{
    nodeType<Type>* currentNode = head;
    nodeType<Type>* deletionNodes;
    nodeType<Type>* afterNode;
    while(currentNode != head)
    {
        deletionNodes = currentNode;
        afterNode = currentNode->prev;
        currentNode = currentNode->next;
        afterNode = afterNode->next;
        currentNode->prev = afterNode;
        delete deletionNodes;
    }
    this->currentSize = 0;
}
template <class Type>
void SortedCircularDLL<Type>::add(const Type& info)
{
    nodeType<Type>* NewNode = new nodeType<Type>;
    NewNode->data = info;
    nodeType<Type>* currentNode;
    nodeType<Type>* prevNode;
    bool found;
    prevNode = head;
    currentNode = head->next;
    while(currentNode != head && !found)
    if(currentNode->data >= info)
    found = true;
    else
    {
        prevNode = prevNode->next;
        currentNode = currentNode->next;
    }
    prevNode->next = NewNode;
    NewNode->prev = prevNode;
    NewNode->next = currentNode;
    currentNode->prev = NewNode;
    this->currentSize++;
}
template <class Type>
void SortedCircularDLL<Type>::addAt(int pos, const Type& info)
{
    add(info);
}
template <class Type>
bool SortedCircularDLL<Type>::remove( const Type& info)
{
    nodeType<Type>* currentNode = head;
    nodeType<Type>* prevNode;
    nodeType<Type>* NodeToRemove;
    currentNode = currentNode->next;
    while(currentNode != head)
    {
        if(currentNode->data == info)
        {
            prevNode = currentNode->next;
            NodeToRemove = currentNode;
            currentNode = currentNode->prev;
            currentNode->next = prevNode;
            prevNode->prev = currentNode;
            delete NodeToRemove;
            this->currentSize--;
            return true;
        }
        else
        {
            currentNode = currentNode->next;
        }
    }
    return false;
}
template <class Type>
int SortedCircularDLL<Type>::removeAll(const Type& e)
{
    int counter = 0;
    while (remove(e))
    counter++;
    return counter;
}
template <class Type>
bool SortedCircularDLL<Type>::removeAt(int pos)
{  nodeType<Type>* currentNode = head->next;
    nodeType<Type>* prevNode;
    nodeType<Type>* NodeToRemove;
    int counterPos = 0 ;
    while(currentNode->next != head)
    {
        if(pos==counterPos)
        {
            prevNode = currentNode->prev;
            NodeToRemove = currentNode;
            currentNode = currentNode->next;
            prevNode->next = currentNode;
            currentNode->prev = prevNode;
            delete NodeToRemove;
            this->currentSize--;
            return true;
        }
        counterPos++;
        currentNode = currentNode->next;
    }
    return false;
}
template <class Type>
int SortedCircularDLL<Type>::count(const Type & info ) const
{
    nodeType<Type>* curPtr = head->next;
    int counter = 0;
    for(nodeType<Type> *curPtr = head->next; curPtr != head; curPtr=curPtr->next)
    if (curPtr->data == info)
    counter++;
    return counter;
}
template <class Type>
Type SortedCircularDLL<Type>::getAt(int pos) const
{
    nodeType<Type> *currentNode = head->next;
    if (pos < 0 || pos >= this->currentSize)
    {
        return -1;
    }
    for (int i = 0; i < pos; i++)
    {
        currentNode = currentNode->next;
    }
    return currentNode->data;
}
template <class Type>
void SortedCircularDLL<Type>::setAt(int pos, const Type& info)
{
    nodeType<Type> *currentNode = head->next;
    if (pos < 0 || pos >= this->currentSize)
    {
        cout<<"Position not found \n";
    }
    for (int i = 0; i < pos; i++)
    {
        currentNode = currentNode->next;
    }
    currentNode->data = info;
}
template <class Type>
Type SortedCircularDLL<Type>::getFirst() const
{
    return head->next->data;
}
template <class Type>
Type SortedCircularDLL<Type>::getLast() const
{
    return head->prev->data;
}
template <class Type>
int SortedCircularDLL<Type>::firstIndex(const Type& info) const
{
    nodeType<Type>* currentNode = head->next;
    int indexFirst = 0;
    while(currentNode != head)
    {
        if(currentNode->data == info)
        return indexFirst;
        indexFirst++;
        currentNode = currentNode->next;
    }
    return -1;
}
template <class Type>
int SortedCircularDLL<Type>::lastIndex(const Type& info) const
{
    nodeType<Type>* currentNode = head->next;
    int indexLast = -1;
    for (int i = 0; i < this->size(); i++)
    {
        if (currentNode->data == info)
        indexLast = i;
        currentNode = currentNode->next;
    }
    return indexLast;
}
template <class Type>
void SortedCircularDLL<Type>::printReverse()
{
    nodeType<Type>* current = head->prev;
    while(current != head)
    {
        cout << current->data << "<->";
        current = current->prev;
    }
    cout << endl;
}
template <class Type>
std::ostream& operator<<(std::ostream& os, const SortedCircularDLL<Type>& List)
{
    for(nodeType<Type> *curPtr = List.head->next; curPtr != List.head; curPtr=curPtr->next)
    {
        os << curPtr->data <<"<->";
    }
    return os;
}
template <class Type>
const SortedCircularDLL<Type>& SortedCircularDLL<Type>::operator=(const SortedCircularDLL<Type>& OtherList)
{
    if (this != &OtherList)
    copyList(OtherList);
    return *this;
}
#endif
