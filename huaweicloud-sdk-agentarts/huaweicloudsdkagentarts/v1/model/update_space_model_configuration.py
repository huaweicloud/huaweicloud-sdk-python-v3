# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateSpaceModelConfiguration:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'agency_name': 'str',
        'llm': 'ModelConfiguration',
        'rerank': 'ModelConfiguration'
    }

    attribute_map = {
        'agency_name': 'agency_name',
        'llm': 'llm',
        'rerank': 'rerank'
    }

    def __init__(self, agency_name=None, llm=None, rerank=None):
        r"""UpdateSpaceModelConfiguration

        The model defined in huaweicloud sdk

        :param agency_name: **参数解释：** IAM 委托名称。用于记忆处理或记忆搜索时获取自定义模型API Key的调用凭据。需要csms:secret:getVersion、kms:cmk:decryptDataKey和agentIdentity::getAuthorizerConfiguration权限。 
        :type agency_name: str
        :param llm: 
        :type llm: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        :param rerank: 
        :type rerank: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        
        

        self._agency_name = None
        self._llm = None
        self._rerank = None
        self.discriminator = None

        if agency_name is not None:
            self.agency_name = agency_name
        if llm is not None:
            self.llm = llm
        if rerank is not None:
            self.rerank = rerank

    @property
    def agency_name(self):
        r"""Gets the agency_name of this UpdateSpaceModelConfiguration.

        **参数解释：** IAM 委托名称。用于记忆处理或记忆搜索时获取自定义模型API Key的调用凭据。需要csms:secret:getVersion、kms:cmk:decryptDataKey和agentIdentity::getAuthorizerConfiguration权限。 

        :return: The agency_name of this UpdateSpaceModelConfiguration.
        :rtype: str
        """
        return self._agency_name

    @agency_name.setter
    def agency_name(self, agency_name):
        r"""Sets the agency_name of this UpdateSpaceModelConfiguration.

        **参数解释：** IAM 委托名称。用于记忆处理或记忆搜索时获取自定义模型API Key的调用凭据。需要csms:secret:getVersion、kms:cmk:decryptDataKey和agentIdentity::getAuthorizerConfiguration权限。 

        :param agency_name: The agency_name of this UpdateSpaceModelConfiguration.
        :type agency_name: str
        """
        self._agency_name = agency_name

    @property
    def llm(self):
        r"""Gets the llm of this UpdateSpaceModelConfiguration.

        :return: The llm of this UpdateSpaceModelConfiguration.
        :rtype: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        return self._llm

    @llm.setter
    def llm(self, llm):
        r"""Sets the llm of this UpdateSpaceModelConfiguration.

        :param llm: The llm of this UpdateSpaceModelConfiguration.
        :type llm: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        self._llm = llm

    @property
    def rerank(self):
        r"""Gets the rerank of this UpdateSpaceModelConfiguration.

        :return: The rerank of this UpdateSpaceModelConfiguration.
        :rtype: :class:`huaweicloudsdkagentarts.v1.ModelConfiguration`
        """
        return self._rerank

    @rerank.setter
    def rerank(self, rerank):
        r"""Sets the rerank of this UpdateSpaceModelConfiguration.

        :param rerank: The rerank of this UpdateSpaceModelConfiguration.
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
        if not isinstance(other, UpdateSpaceModelConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
