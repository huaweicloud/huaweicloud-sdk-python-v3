# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreKnowledgeBaseChatReferenceInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'doc_id': 'str',
        'chunk_id': 'str',
        'title': 'str',
        'chunk_text': 'str',
        'update_date_time': 'str',
        'doc_type': 'str',
        'file_path': 'str',
        'category': 'str',
        'tags': 'list[str]',
        'score': 'float',
        'subtitle': 'str',
        'repo_id': 'str',
        'image_ids': 'list[str]',
        'image_paths': 'list[str]'
    }

    attribute_map = {
        'doc_id': 'doc_id',
        'chunk_id': 'chunk_id',
        'title': 'title',
        'chunk_text': 'chunk_text',
        'update_date_time': 'update_date_time',
        'doc_type': 'doc_type',
        'file_path': 'file_path',
        'category': 'category',
        'tags': 'tags',
        'score': 'score',
        'subtitle': 'subtitle',
        'repo_id': 'repo_id',
        'image_ids': 'image_ids',
        'image_paths': 'image_paths'
    }

    def __init__(self, doc_id=None, chunk_id=None, title=None, chunk_text=None, update_date_time=None, doc_type=None, file_path=None, category=None, tags=None, score=None, subtitle=None, repo_id=None, image_ids=None, image_paths=None):
        r"""CoreKnowledgeBaseChatReferenceInfo

        The model defined in huaweicloud sdk

        :param doc_id: 文件id（或FAQ id），最小长度：1，最大长度：64
        :type doc_id: str
        :param chunk_id: 分片id，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9_-]+$
        :type chunk_id: str
        :param title: 标题，最小长度：1，最大长度：65535
        :type title: str
        :param chunk_text: 文本内容，最小长度：1，最大长度：65535
        :type chunk_text: str
        :param update_date_time: 更新时间，最小长度：1，最大长度：64
        :type update_date_time: str
        :param doc_type: 文档类型（doc-文档，faq-问答），最小长度：1，最大长度：64
        :type doc_type: str
        :param file_path: 文档归档路径，最小长度：1，最大长度：64
        :type file_path: str
        :param category: 文档目录，单值，对应目录树中的叶子节点，最小长度：4，最大长度：255
        :type category: str
        :param tags: 文档标签列表，数组长度：0 - 250
        :type tags: list[str]
        :param score: ES打分，最小值：0，最大值：10000
        :type score: float
        :param subtitle: 文档子标题，最小长度：1，最大长度：65535
        :type subtitle: str
        :param repo_id: 知识库标识，最小长度：1，最大长度：64
        :type repo_id: str
        :param image_ids: 切片中图片的id列表，数组长度：0 - 100
        :type image_ids: list[str]
        :param image_paths: 切片中图片的访问路径列表，数组长度：0 - 100
        :type image_paths: list[str]
        """
        
        

        self._doc_id = None
        self._chunk_id = None
        self._title = None
        self._chunk_text = None
        self._update_date_time = None
        self._doc_type = None
        self._file_path = None
        self._category = None
        self._tags = None
        self._score = None
        self._subtitle = None
        self._repo_id = None
        self._image_ids = None
        self._image_paths = None
        self.discriminator = None

        if doc_id is not None:
            self.doc_id = doc_id
        if chunk_id is not None:
            self.chunk_id = chunk_id
        if title is not None:
            self.title = title
        if chunk_text is not None:
            self.chunk_text = chunk_text
        if update_date_time is not None:
            self.update_date_time = update_date_time
        if doc_type is not None:
            self.doc_type = doc_type
        if file_path is not None:
            self.file_path = file_path
        if category is not None:
            self.category = category
        if tags is not None:
            self.tags = tags
        if score is not None:
            self.score = score
        if subtitle is not None:
            self.subtitle = subtitle
        if repo_id is not None:
            self.repo_id = repo_id
        if image_ids is not None:
            self.image_ids = image_ids
        if image_paths is not None:
            self.image_paths = image_paths

    @property
    def doc_id(self):
        r"""Gets the doc_id of this CoreKnowledgeBaseChatReferenceInfo.

        文件id（或FAQ id），最小长度：1，最大长度：64

        :return: The doc_id of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: str
        """
        return self._doc_id

    @doc_id.setter
    def doc_id(self, doc_id):
        r"""Sets the doc_id of this CoreKnowledgeBaseChatReferenceInfo.

        文件id（或FAQ id），最小长度：1，最大长度：64

        :param doc_id: The doc_id of this CoreKnowledgeBaseChatReferenceInfo.
        :type doc_id: str
        """
        self._doc_id = doc_id

    @property
    def chunk_id(self):
        r"""Gets the chunk_id of this CoreKnowledgeBaseChatReferenceInfo.

        分片id，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9_-]+$

        :return: The chunk_id of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: str
        """
        return self._chunk_id

    @chunk_id.setter
    def chunk_id(self, chunk_id):
        r"""Sets the chunk_id of this CoreKnowledgeBaseChatReferenceInfo.

        分片id，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9_-]+$

        :param chunk_id: The chunk_id of this CoreKnowledgeBaseChatReferenceInfo.
        :type chunk_id: str
        """
        self._chunk_id = chunk_id

    @property
    def title(self):
        r"""Gets the title of this CoreKnowledgeBaseChatReferenceInfo.

        标题，最小长度：1，最大长度：65535

        :return: The title of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: str
        """
        return self._title

    @title.setter
    def title(self, title):
        r"""Sets the title of this CoreKnowledgeBaseChatReferenceInfo.

        标题，最小长度：1，最大长度：65535

        :param title: The title of this CoreKnowledgeBaseChatReferenceInfo.
        :type title: str
        """
        self._title = title

    @property
    def chunk_text(self):
        r"""Gets the chunk_text of this CoreKnowledgeBaseChatReferenceInfo.

        文本内容，最小长度：1，最大长度：65535

        :return: The chunk_text of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: str
        """
        return self._chunk_text

    @chunk_text.setter
    def chunk_text(self, chunk_text):
        r"""Sets the chunk_text of this CoreKnowledgeBaseChatReferenceInfo.

        文本内容，最小长度：1，最大长度：65535

        :param chunk_text: The chunk_text of this CoreKnowledgeBaseChatReferenceInfo.
        :type chunk_text: str
        """
        self._chunk_text = chunk_text

    @property
    def update_date_time(self):
        r"""Gets the update_date_time of this CoreKnowledgeBaseChatReferenceInfo.

        更新时间，最小长度：1，最大长度：64

        :return: The update_date_time of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: str
        """
        return self._update_date_time

    @update_date_time.setter
    def update_date_time(self, update_date_time):
        r"""Sets the update_date_time of this CoreKnowledgeBaseChatReferenceInfo.

        更新时间，最小长度：1，最大长度：64

        :param update_date_time: The update_date_time of this CoreKnowledgeBaseChatReferenceInfo.
        :type update_date_time: str
        """
        self._update_date_time = update_date_time

    @property
    def doc_type(self):
        r"""Gets the doc_type of this CoreKnowledgeBaseChatReferenceInfo.

        文档类型（doc-文档，faq-问答），最小长度：1，最大长度：64

        :return: The doc_type of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: str
        """
        return self._doc_type

    @doc_type.setter
    def doc_type(self, doc_type):
        r"""Sets the doc_type of this CoreKnowledgeBaseChatReferenceInfo.

        文档类型（doc-文档，faq-问答），最小长度：1，最大长度：64

        :param doc_type: The doc_type of this CoreKnowledgeBaseChatReferenceInfo.
        :type doc_type: str
        """
        self._doc_type = doc_type

    @property
    def file_path(self):
        r"""Gets the file_path of this CoreKnowledgeBaseChatReferenceInfo.

        文档归档路径，最小长度：1，最大长度：64

        :return: The file_path of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: str
        """
        return self._file_path

    @file_path.setter
    def file_path(self, file_path):
        r"""Sets the file_path of this CoreKnowledgeBaseChatReferenceInfo.

        文档归档路径，最小长度：1，最大长度：64

        :param file_path: The file_path of this CoreKnowledgeBaseChatReferenceInfo.
        :type file_path: str
        """
        self._file_path = file_path

    @property
    def category(self):
        r"""Gets the category of this CoreKnowledgeBaseChatReferenceInfo.

        文档目录，单值，对应目录树中的叶子节点，最小长度：4，最大长度：255

        :return: The category of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: str
        """
        return self._category

    @category.setter
    def category(self, category):
        r"""Sets the category of this CoreKnowledgeBaseChatReferenceInfo.

        文档目录，单值，对应目录树中的叶子节点，最小长度：4，最大长度：255

        :param category: The category of this CoreKnowledgeBaseChatReferenceInfo.
        :type category: str
        """
        self._category = category

    @property
    def tags(self):
        r"""Gets the tags of this CoreKnowledgeBaseChatReferenceInfo.

        文档标签列表，数组长度：0 - 250

        :return: The tags of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: list[str]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CoreKnowledgeBaseChatReferenceInfo.

        文档标签列表，数组长度：0 - 250

        :param tags: The tags of this CoreKnowledgeBaseChatReferenceInfo.
        :type tags: list[str]
        """
        self._tags = tags

    @property
    def score(self):
        r"""Gets the score of this CoreKnowledgeBaseChatReferenceInfo.

        ES打分，最小值：0，最大值：10000

        :return: The score of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: float
        """
        return self._score

    @score.setter
    def score(self, score):
        r"""Sets the score of this CoreKnowledgeBaseChatReferenceInfo.

        ES打分，最小值：0，最大值：10000

        :param score: The score of this CoreKnowledgeBaseChatReferenceInfo.
        :type score: float
        """
        self._score = score

    @property
    def subtitle(self):
        r"""Gets the subtitle of this CoreKnowledgeBaseChatReferenceInfo.

        文档子标题，最小长度：1，最大长度：65535

        :return: The subtitle of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: str
        """
        return self._subtitle

    @subtitle.setter
    def subtitle(self, subtitle):
        r"""Sets the subtitle of this CoreKnowledgeBaseChatReferenceInfo.

        文档子标题，最小长度：1，最大长度：65535

        :param subtitle: The subtitle of this CoreKnowledgeBaseChatReferenceInfo.
        :type subtitle: str
        """
        self._subtitle = subtitle

    @property
    def repo_id(self):
        r"""Gets the repo_id of this CoreKnowledgeBaseChatReferenceInfo.

        知识库标识，最小长度：1，最大长度：64

        :return: The repo_id of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: str
        """
        return self._repo_id

    @repo_id.setter
    def repo_id(self, repo_id):
        r"""Sets the repo_id of this CoreKnowledgeBaseChatReferenceInfo.

        知识库标识，最小长度：1，最大长度：64

        :param repo_id: The repo_id of this CoreKnowledgeBaseChatReferenceInfo.
        :type repo_id: str
        """
        self._repo_id = repo_id

    @property
    def image_ids(self):
        r"""Gets the image_ids of this CoreKnowledgeBaseChatReferenceInfo.

        切片中图片的id列表，数组长度：0 - 100

        :return: The image_ids of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: list[str]
        """
        return self._image_ids

    @image_ids.setter
    def image_ids(self, image_ids):
        r"""Sets the image_ids of this CoreKnowledgeBaseChatReferenceInfo.

        切片中图片的id列表，数组长度：0 - 100

        :param image_ids: The image_ids of this CoreKnowledgeBaseChatReferenceInfo.
        :type image_ids: list[str]
        """
        self._image_ids = image_ids

    @property
    def image_paths(self):
        r"""Gets the image_paths of this CoreKnowledgeBaseChatReferenceInfo.

        切片中图片的访问路径列表，数组长度：0 - 100

        :return: The image_paths of this CoreKnowledgeBaseChatReferenceInfo.
        :rtype: list[str]
        """
        return self._image_paths

    @image_paths.setter
    def image_paths(self, image_paths):
        r"""Sets the image_paths of this CoreKnowledgeBaseChatReferenceInfo.

        切片中图片的访问路径列表，数组长度：0 - 100

        :param image_paths: The image_paths of this CoreKnowledgeBaseChatReferenceInfo.
        :type image_paths: list[str]
        """
        self._image_paths = image_paths

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, CoreKnowledgeBaseChatReferenceInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
