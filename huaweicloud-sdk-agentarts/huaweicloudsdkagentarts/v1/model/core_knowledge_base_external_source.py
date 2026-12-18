# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreKnowledgeBaseExternalSource:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'knowledge_base_connector_id': 'str',
        'knowledge_base_connection_id': 'str',
        'knowledge_base_connection_name': 'str',
        'detail_page_url': 'str'
    }

    attribute_map = {
        'knowledge_base_connector_id': 'knowledge_base_connector_id',
        'knowledge_base_connection_id': 'knowledge_base_connection_id',
        'knowledge_base_connection_name': 'knowledge_base_connection_name',
        'detail_page_url': 'detail_page_url'
    }

    def __init__(self, knowledge_base_connector_id=None, knowledge_base_connection_id=None, knowledge_base_connection_name=None, detail_page_url=None):
        r"""CoreKnowledgeBaseExternalSource

        The model defined in huaweicloud sdk

        :param knowledge_base_connector_id: 第三方知识库的连接器ID，最小长度：1，最大长度：100
        :type knowledge_base_connector_id: str
        :param knowledge_base_connection_id: 第三方知识库的连接ID，最小长度：1，最大长度：100
        :type knowledge_base_connection_id: str
        :param knowledge_base_connection_name: 第三方知识库的连接名称，最小长度：0，最大长度：100
        :type knowledge_base_connection_name: str
        :param detail_page_url: 第三方知识库详情页的跳转地址，最小长度：0，最大长度：1000
        :type detail_page_url: str
        """
        
        

        self._knowledge_base_connector_id = None
        self._knowledge_base_connection_id = None
        self._knowledge_base_connection_name = None
        self._detail_page_url = None
        self.discriminator = None

        if knowledge_base_connector_id is not None:
            self.knowledge_base_connector_id = knowledge_base_connector_id
        if knowledge_base_connection_id is not None:
            self.knowledge_base_connection_id = knowledge_base_connection_id
        if knowledge_base_connection_name is not None:
            self.knowledge_base_connection_name = knowledge_base_connection_name
        if detail_page_url is not None:
            self.detail_page_url = detail_page_url

    @property
    def knowledge_base_connector_id(self):
        r"""Gets the knowledge_base_connector_id of this CoreKnowledgeBaseExternalSource.

        第三方知识库的连接器ID，最小长度：1，最大长度：100

        :return: The knowledge_base_connector_id of this CoreKnowledgeBaseExternalSource.
        :rtype: str
        """
        return self._knowledge_base_connector_id

    @knowledge_base_connector_id.setter
    def knowledge_base_connector_id(self, knowledge_base_connector_id):
        r"""Sets the knowledge_base_connector_id of this CoreKnowledgeBaseExternalSource.

        第三方知识库的连接器ID，最小长度：1，最大长度：100

        :param knowledge_base_connector_id: The knowledge_base_connector_id of this CoreKnowledgeBaseExternalSource.
        :type knowledge_base_connector_id: str
        """
        self._knowledge_base_connector_id = knowledge_base_connector_id

    @property
    def knowledge_base_connection_id(self):
        r"""Gets the knowledge_base_connection_id of this CoreKnowledgeBaseExternalSource.

        第三方知识库的连接ID，最小长度：1，最大长度：100

        :return: The knowledge_base_connection_id of this CoreKnowledgeBaseExternalSource.
        :rtype: str
        """
        return self._knowledge_base_connection_id

    @knowledge_base_connection_id.setter
    def knowledge_base_connection_id(self, knowledge_base_connection_id):
        r"""Sets the knowledge_base_connection_id of this CoreKnowledgeBaseExternalSource.

        第三方知识库的连接ID，最小长度：1，最大长度：100

        :param knowledge_base_connection_id: The knowledge_base_connection_id of this CoreKnowledgeBaseExternalSource.
        :type knowledge_base_connection_id: str
        """
        self._knowledge_base_connection_id = knowledge_base_connection_id

    @property
    def knowledge_base_connection_name(self):
        r"""Gets the knowledge_base_connection_name of this CoreKnowledgeBaseExternalSource.

        第三方知识库的连接名称，最小长度：0，最大长度：100

        :return: The knowledge_base_connection_name of this CoreKnowledgeBaseExternalSource.
        :rtype: str
        """
        return self._knowledge_base_connection_name

    @knowledge_base_connection_name.setter
    def knowledge_base_connection_name(self, knowledge_base_connection_name):
        r"""Sets the knowledge_base_connection_name of this CoreKnowledgeBaseExternalSource.

        第三方知识库的连接名称，最小长度：0，最大长度：100

        :param knowledge_base_connection_name: The knowledge_base_connection_name of this CoreKnowledgeBaseExternalSource.
        :type knowledge_base_connection_name: str
        """
        self._knowledge_base_connection_name = knowledge_base_connection_name

    @property
    def detail_page_url(self):
        r"""Gets the detail_page_url of this CoreKnowledgeBaseExternalSource.

        第三方知识库详情页的跳转地址，最小长度：0，最大长度：1000

        :return: The detail_page_url of this CoreKnowledgeBaseExternalSource.
        :rtype: str
        """
        return self._detail_page_url

    @detail_page_url.setter
    def detail_page_url(self, detail_page_url):
        r"""Sets the detail_page_url of this CoreKnowledgeBaseExternalSource.

        第三方知识库详情页的跳转地址，最小长度：0，最大长度：1000

        :param detail_page_url: The detail_page_url of this CoreKnowledgeBaseExternalSource.
        :type detail_page_url: str
        """
        self._detail_page_url = detail_page_url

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
        if not isinstance(other, CoreKnowledgeBaseExternalSource):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
