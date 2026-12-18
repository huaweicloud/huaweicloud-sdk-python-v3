# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreKnowledgeBaseModelConf:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'embedding_model': 'CoreKnowledgeBaseModelInfo',
        'rerank_model': 'CoreKnowledgeBaseModelInfo',
        'network_configuration': 'CoreKnowledgeBaseModelNetworkConfiguration'
    }

    attribute_map = {
        'embedding_model': 'embedding_model',
        'rerank_model': 'rerank_model',
        'network_configuration': 'network_configuration'
    }

    def __init__(self, embedding_model=None, rerank_model=None, network_configuration=None):
        r"""CoreKnowledgeBaseModelConf

        The model defined in huaweicloud sdk

        :param embedding_model: 向量模型配置，用于将文本转化为向量用于检索。
        :type embedding_model: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelInfo`
        :param rerank_model: 精排模型配置，用于对检索结果重排序以提升相关性。
        :type rerank_model: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelInfo`
        :param network_configuration: 模型提供商网络配置，自定义模型 VPC 模式时必填。
        :type network_configuration: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelNetworkConfiguration`
        """
        
        

        self._embedding_model = None
        self._rerank_model = None
        self._network_configuration = None
        self.discriminator = None

        if embedding_model is not None:
            self.embedding_model = embedding_model
        if rerank_model is not None:
            self.rerank_model = rerank_model
        if network_configuration is not None:
            self.network_configuration = network_configuration

    @property
    def embedding_model(self):
        r"""Gets the embedding_model of this CoreKnowledgeBaseModelConf.

        向量模型配置，用于将文本转化为向量用于检索。

        :return: The embedding_model of this CoreKnowledgeBaseModelConf.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelInfo`
        """
        return self._embedding_model

    @embedding_model.setter
    def embedding_model(self, embedding_model):
        r"""Sets the embedding_model of this CoreKnowledgeBaseModelConf.

        向量模型配置，用于将文本转化为向量用于检索。

        :param embedding_model: The embedding_model of this CoreKnowledgeBaseModelConf.
        :type embedding_model: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelInfo`
        """
        self._embedding_model = embedding_model

    @property
    def rerank_model(self):
        r"""Gets the rerank_model of this CoreKnowledgeBaseModelConf.

        精排模型配置，用于对检索结果重排序以提升相关性。

        :return: The rerank_model of this CoreKnowledgeBaseModelConf.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelInfo`
        """
        return self._rerank_model

    @rerank_model.setter
    def rerank_model(self, rerank_model):
        r"""Sets the rerank_model of this CoreKnowledgeBaseModelConf.

        精排模型配置，用于对检索结果重排序以提升相关性。

        :param rerank_model: The rerank_model of this CoreKnowledgeBaseModelConf.
        :type rerank_model: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelInfo`
        """
        self._rerank_model = rerank_model

    @property
    def network_configuration(self):
        r"""Gets the network_configuration of this CoreKnowledgeBaseModelConf.

        模型提供商网络配置，自定义模型 VPC 模式时必填。

        :return: The network_configuration of this CoreKnowledgeBaseModelConf.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelNetworkConfiguration`
        """
        return self._network_configuration

    @network_configuration.setter
    def network_configuration(self, network_configuration):
        r"""Sets the network_configuration of this CoreKnowledgeBaseModelConf.

        模型提供商网络配置，自定义模型 VPC 模式时必填。

        :param network_configuration: The network_configuration of this CoreKnowledgeBaseModelConf.
        :type network_configuration: :class:`huaweicloudsdkagentarts.v1.CoreKnowledgeBaseModelNetworkConfiguration`
        """
        self._network_configuration = network_configuration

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
        if not isinstance(other, CoreKnowledgeBaseModelConf):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
