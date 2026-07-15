#include "wn/Synset.hpp"

wn::Synset::Synset() : identifier(""), partOfSpeech("") {
}

wn::Synset::Synset(const std::string& identifier, const std::string& partOfSpeech) : identifier(identifier), partOfSpeech(partOfSpeech) {
}

wn::Synset::~Synset() {
}

const wn::Synset** wn::Synset::antonyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::hypernyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::hyponyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::instance_hypernyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::instance_hyponyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::member_holonyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::part_holonyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::substance_holonyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::member_meronyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::part_meronyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::substance_meronyms(void) const {
    return nullptr;
}

const wn::Synset** wn::Synset::root_hypernyms(void) const {
    return nullptr;
}

const char** wn::Synset::lemma_names(void) const {
    return nullptr;
}

const char** wn::Synset::domains(void) const {
    return nullptr;
}

const std::string& wn::Synset::identity() const {
    return identifier;
}

const std::string& wn::Synset::pos() const {
    return partOfSpeech;
}

