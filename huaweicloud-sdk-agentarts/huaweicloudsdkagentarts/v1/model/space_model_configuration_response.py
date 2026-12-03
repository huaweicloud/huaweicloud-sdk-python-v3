# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SpaceModelConfigurationResponse:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'model_provider': 'SpaceModelProviderResponse',
        'agency_name': 'str',
        'llm': 'ModelConfiguration',
        'embedding': 'ModelConfiguration',
        'rerank': 'ModelConfiguration'
    }

    attribute_map = {
        'model_provider': 'model_provider',
        'agency_name': 'agency_name',
        'llm': 'llm',
        'embedding': 'embedding',
        'rerank': 'rerank'
    }

    def __init__(self, model_provider=None, agency_name=None, llm=None, embedding=None, rerank=None):
        r"""SpaceModelConfigurationResponse

        The model defined in huaweicloud sdk

        :param model_provider: 
        :type model_provider: :class:`huaweicloudsdkagentarts.v1.SpaceModelProviderResponse`
        :param agency_name: **参数解释：** IAM 委托名称。用于记忆处理或记忆搜索时获取自定义模型API Key的调用凭据。需要csms:secret:getVersion、kms:cmk:decryptDataKey和agentIdentity::getAuthorizerConfiguration权限。 
        :type agency_name: str
        :param llm: 
        :type llm: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        :param embedding: 
        :type embedding: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        :param rerank: 
        :type rerank: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        
        

        self._model_provider = None
        self._agency_name = None
        self._llm = None
        self._embedding = None
        self._rerank = None
        self.discriminator = None

        self.model_provider = model_provider
        self.agency_name = agency_name
        self.llm = llm
        self.embedding = embedding
        self.rerank = rerank

    @property
    def model_provider(self):
        r"""Gets the model_provider of this SpaceModelConfigurationResponse.

        :return: The model_provider of this SpaceModelConfigurationResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.SpaceModelProviderResponse`
        """
        return self._model_provider

    @model_provider.setter
    def model_provider(self, model_provider):
        r"""Sets the model_provider of this SpaceModelConfigurationResponse.

        :param model_provider: The model_provider of this SpaceModelConfigurationResponse.
        :type model_provider: :class:`huaweicloudsdkagentarts.v1.SpaceModelProviderResponse`
        """
        self._model_provider = model_provider

    @property
    def agency_name(self):
        r"""Gets the agency_name of this SpaceModelConfigurationResponse.

        **参数解释：** IAM 委托名称。用于记忆处理或记忆搜索时获取自定义模型API Key的调用凭据。需要csms:secret:getVersion、kms:cmk:decryptDataKey和agentIdentity::getAuthorizerConfiguration权限。 

        :return: The agency_name of this SpaceModelConfigurationResponse.
        :rtype: str
        """
        return self._agency_name

    @agency_name.setter
    def agency_name(self, agency_name):
        r"""Sets the agency_name of this SpaceModelConfigurationResponse.

        **参数解释：** IAM 委托名称。用于记忆处理或记忆搜索时获取自定义模型API Key的调用凭据。需要csms:secret:getVersion、kms:cmk:decryptDataKey和agentIdentity::getAuthorizerConfiguration权限。 

        :param agency_name: The agency_name of this SpaceModelConfigurationResponse.
        :type agency_name: str
        """
        self._agency_name = agency_name

    @property
    def llm(self):
        r"""Gets the llm of this SpaceModelConfigurationResponse.

        :return: The llm of this SpaceModelConfigurationResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        return self._llm

    @llm.setter
    def llm(self, llm):
        r"""Sets the llm of this SpaceModelConfigurationResponse.

        :param llm: The llm of this SpaceModelConfigurationResponse.
        :type llm: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        self._llm = llm

    @property
    def embedding(self):
        r"""Gets the embedding of this SpaceModelConfigurationResponse.

        :return: The embedding of this SpaceModelConfigurationResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        return self._embedding

    @embedding.setter
    def embedding(self, embedding):
        r"""Sets the embedding of this SpaceModelConfigurationResponse.

        :param embedding: The embedding of this SpaceModelConfigurationResponse.
        :type embedding: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        self._embedding = embedding

    @property
    def rerank(self):
        r"""Gets the rerank of this SpaceModelConfigurationResponse.

        :return: The rerank of this SpaceModelConfigurationResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        return self._rerank

    @rerank.setter
    def rerank(self, rerank):
        r"""Sets the rerank of this SpaceModelConfigurationResponse.

        :param rerank: The rerank of this SpaceModelConfigurationResponse.
        :type rerank: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        self._rerank = rerank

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
        if not isinstance(other, SpaceModelConfigurationResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
