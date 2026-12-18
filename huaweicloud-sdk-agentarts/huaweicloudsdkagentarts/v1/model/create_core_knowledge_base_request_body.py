# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreKnowledgeBaseRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'description': 'str',
        'model_conf': 'CoreKnowledgeBaseModelConf',
        'parse_conf': 'CoreKnowledgeBaseParseConf',
        'data_sources': 'list[CoreKnowledgeBaseDataSource]'
    }

    attribute_map = {
        'name': 'name',
        'description': 'description',
        'model_conf': 'model_conf',
        'parse_conf': 'parse_conf',
        'data_sources': 'data_sources'
    }

    def __init__(self, name=None, description=None, model_conf=None, parse_conf=None, data_sources=None):
        r"""CreateCoreKnowledgeBaseRequestBody

        The model defined in huaweicloud sdk

        :param name: 知识库名称，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9-]+$
        :type name: str
        :param description: 知识库的描述，尽可能的准确简短描述知识库的用途，最小长度：0，最大长度：1000
        :type description: str
        :param model_conf: 模型配置，包含向量模型和精排模型。
        :type model_conf: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelConf`
        :param parse_conf: 切片配置，定义文档切分为知识片段的方式。
        :type parse_conf: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseParseConf`
        :param data_sources: 数据源列表，知识库的文档来源配置，当前支持OBS数据源，数组长度：1 - 100
        :type data_sources: list[:class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseDataSource`]
        """
        
        

        self._name = None
        self._description = None
        self._model_conf = None
        self._parse_conf = None
        self._data_sources = None
        self.discriminator = None

        self.name = name
        if description is not None:
            self.description = description
        if model_conf is not None:
            self.model_conf = model_conf
        self.parse_conf = parse_conf
        if data_sources is not None:
            self.data_sources = data_sources

    @property
    def name(self):
        r"""Gets the name of this CreateCoreKnowledgeBaseRequestBody.

        知识库名称，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9-]+$

        :return: The name of this CreateCoreKnowledgeBaseRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateCoreKnowledgeBaseRequestBody.

        知识库名称，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9-]+$

        :param name: The name of this CreateCoreKnowledgeBaseRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this CreateCoreKnowledgeBaseRequestBody.

        知识库的描述，尽可能的准确简短描述知识库的用途，最小长度：0，最大长度：1000

        :return: The description of this CreateCoreKnowledgeBaseRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CreateCoreKnowledgeBaseRequestBody.

        知识库的描述，尽可能的准确简短描述知识库的用途，最小长度：0，最大长度：1000

        :param description: The description of this CreateCoreKnowledgeBaseRequestBody.
        :type description: str
        """
        self._description = description

    @property
    def model_conf(self):
        r"""Gets the model_conf of this CreateCoreKnowledgeBaseRequestBody.

        模型配置，包含向量模型和精排模型。

        :return: The model_conf of this CreateCoreKnowledgeBaseRequestBody.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelConf`
        """
        return self._model_conf

    @model_conf.setter
    def model_conf(self, model_conf):
        r"""Sets the model_conf of this CreateCoreKnowledgeBaseRequestBody.

        模型配置，包含向量模型和精排模型。

        :param model_conf: The model_conf of this CreateCoreKnowledgeBaseRequestBody.
        :type model_conf: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelConf`
        """
        self._model_conf = model_conf

    @property
    def parse_conf(self):
        r"""Gets the parse_conf of this CreateCoreKnowledgeBaseRequestBody.

        切片配置，定义文档切分为知识片段的方式。

        :return: The parse_conf of this CreateCoreKnowledgeBaseRequestBody.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseParseConf`
        """
        return self._parse_conf

    @parse_conf.setter
    def parse_conf(self, parse_conf):
        r"""Sets the parse_conf of this CreateCoreKnowledgeBaseRequestBody.

        切片配置，定义文档切分为知识片段的方式。

        :param parse_conf: The parse_conf of this CreateCoreKnowledgeBaseRequestBody.
        :type parse_conf: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseParseConf`
        """
        self._parse_conf = parse_conf

    @property
    def data_sources(self):
        r"""Gets the data_sources of this CreateCoreKnowledgeBaseRequestBody.

        数据源列表，知识库的文档来源配置，当前支持OBS数据源，数组长度：1 - 100

        :return: The data_sources of this CreateCoreKnowledgeBaseRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseDataSource`]
        """
        return self._data_sources

    @data_sources.setter
    def data_sources(self, data_sources):
        r"""Sets the data_sources of this CreateCoreKnowledgeBaseRequestBody.

        数据源列表，知识库的文档来源配置，当前支持OBS数据源，数组长度：1 - 100

        :param data_sources: The data_sources of this CreateCoreKnowledgeBaseRequestBody.
        :type data_sources: list[:class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseDataSource`]
        """
        self._data_sources = data_sources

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
        if not isinstance(other, CreateCoreKnowledgeBaseRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
