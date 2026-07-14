#include "wn/Synset.hpp"

wn::Synset::Synset(const std::string& partOfSpeech) : partOfSpeech(partOfSpeech) {
}

wn::Synset::~Synset() {
}

const std::string& wn::Synset::pos() const {
    return partOfSpeech;
}

const wn::Synset** wn::Synset::hypernyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::hyponyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::member_holonyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::root_hypernyms(void) const {
    return nullptr;
}

const char** wn::Synset::lemma_names(void) const {
    return nullptr;
}

