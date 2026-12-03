# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListHypernodeTypesRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'family': 'str',
        'status': 'str',
        'arch': 'str',
        'generation': 'str',
        'hypernode_form': 'str',
        'marker': 'str',
        'limit': 'int'
    }

    attribute_map = {
        'family': 'family',
        'status': 'status',
        'arch': 'arch',
        'generation': 'generation',
        'hypernode_form': 'hypernode_form',
        'marker': 'marker',
        'limit': 'limit'
    }

    def __init__(self, family=None, status=None, arch=None, generation=None, hypernode_form=None, marker=None, limit=None):
        r"""ListHypernodeTypesRequest

        The model defined in huaweicloud sdk

        :param family: **参数解释**: 规格族名称，用于按规格族过滤查询结果。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type family: str
        :param status: **参数解释**: 规格售卖状态，用于按状态过滤查询结果。 **约束限制**: 不涉及。 **取值范围**:  - obt: 公测，规格处于公测阶段。 - normal: 正常，规格对所有用户开放购买。 - sellout: 售罄，规格资源已售完，暂不可购买。 - abandon: 废弃，规格已废弃，不可购买。  **默认取值**: 不涉及。 
        :type status: str
        :param arch: **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 
        :type arch: str
        :param generation: **参数解释**: 规格代次，按指定代次过滤资源。 **约束限制**: 不涉及。 **取值范围**: 规格（芯片）代次枚举值：A5（Ascend5）。 **默认取值**: 不涉及。 
        :type generation: str
        :param hypernode_form: **参数解释**: 超节点规格形态，用于按规格形态过滤查询结果，区分PC16和A5-1D-POD。 **约束限制**: 不涉及。 **取值范围**:  - superpod: A5-1D-POD形态 - basepod: PC16形态  **默认取值**: 不涉及。 
        :type hypernode_form: str
        :param marker: **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type marker: str
        :param limit: **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 
        :type limit: int
        """
        
        

        self._family = None
        self._status = None
        self._arch = None
        self._generation = None
        self._hypernode_form = None
        self._marker = None
        self._limit = None
        self.discriminator = None

        if family is not None:
            self.family = family
        if status is not None:
            self.status = status
        if arch is not None:
            self.arch = arch
        if generation is not None:
            self.generation = generation
        if hypernode_form is not None:
            self.hypernode_form = hypernode_form
        if marker is not None:
            self.marker = marker
        if limit is not None:
            self.limit = limit

    @property
    def family(self):
        r"""Gets the family of this ListHypernodeTypesRequest.

        **参数解释**: 规格族名称，用于按规格族过滤查询结果。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The family of this ListHypernodeTypesRequest.
        :rtype: str
        """
        return self._family

    @family.setter
    def family(self, family):
        r"""Sets the family of this ListHypernodeTypesRequest.

        **参数解释**: 规格族名称，用于按规格族过滤查询结果。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param family: The family of this ListHypernodeTypesRequest.
        :type family: str
        """
        self._family = family

    @property
    def status(self):
        r"""Gets the status of this ListHypernodeTypesRequest.

        **参数解释**: 规格售卖状态，用于按状态过滤查询结果。 **约束限制**: 不涉及。 **取值范围**:  - obt: 公测，规格处于公测阶段。 - normal: 正常，规格对所有用户开放购买。 - sellout: 售罄，规格资源已售完，暂不可购买。 - abandon: 废弃，规格已废弃，不可购买。  **默认取值**: 不涉及。 

        :return: The status of this ListHypernodeTypesRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListHypernodeTypesRequest.

        **参数解释**: 规格售卖状态，用于按状态过滤查询结果。 **约束限制**: 不涉及。 **取值范围**:  - obt: 公测，规格处于公测阶段。 - normal: 正常，规格对所有用户开放购买。 - sellout: 售罄，规格资源已售完，暂不可购买。 - abandon: 废弃，规格已废弃，不可购买。  **默认取值**: 不涉及。 

        :param status: The status of this ListHypernodeTypesRequest.
        :type status: str
        """
        self._status = status

    @property
    def arch(self):
        r"""Gets the arch of this ListHypernodeTypesRequest.

        **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 

        :return: The arch of this ListHypernodeTypesRequest.
        :rtype: str
        """
        return self._arch

    @arch.setter
    def arch(self, arch):
        r"""Sets the arch of this ListHypernodeTypesRequest.

        **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 

        :param arch: The arch of this ListHypernodeTypesRequest.
        :type arch: str
        """
        self._arch = arch

    @property
    def generation(self):
        r"""Gets the generation of this ListHypernodeTypesRequest.

        **参数解释**: 规格代次，按指定代次过滤资源。 **约束限制**: 不涉及。 **取值范围**: 规格（芯片）代次枚举值：A5（Ascend5）。 **默认取值**: 不涉及。 

        :return: The generation of this ListHypernodeTypesRequest.
        :rtype: str
        """
        return self._generation

    @generation.setter
    def generation(self, generation):
        r"""Sets the generation of this ListHypernodeTypesRequest.

        **参数解释**: 规格代次，按指定代次过滤资源。 **约束限制**: 不涉及。 **取值范围**: 规格（芯片）代次枚举值：A5（Ascend5）。 **默认取值**: 不涉及。 

        :param generation: The generation of this ListHypernodeTypesRequest.
        :type generation: str
        """
        self._generation = generation

    @property
    def hypernode_form(self):
        r"""Gets the hypernode_form of this ListHypernodeTypesRequest.

        **参数解释**: 超节点规格形态，用于按规格形态过滤查询结果，区分PC16和A5-1D-POD。 **约束限制**: 不涉及。 **取值范围**:  - superpod: A5-1D-POD形态 - basepod: PC16形态  **默认取值**: 不涉及。 

        :return: The hypernode_form of this ListHypernodeTypesRequest.
        :rtype: str
        """
        return self._hypernode_form

    @hypernode_form.setter
    def hypernode_form(self, hypernode_form):
        r"""Sets the hypernode_form of this ListHypernodeTypesRequest.

        **参数解释**: 超节点规格形态，用于按规格形态过滤查询结果，区分PC16和A5-1D-POD。 **约束限制**: 不涉及。 **取值范围**:  - superpod: A5-1D-POD形态 - basepod: PC16形态  **默认取值**: 不涉及。 

        :param hypernode_form: The hypernode_form of this ListHypernodeTypesRequest.
        :type hypernode_form: str
        """
        self._hypernode_form = hypernode_form

    @property
    def marker(self):
        r"""Gets the marker of this ListHypernodeTypesRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The marker of this ListHypernodeTypesRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListHypernodeTypesRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param marker: The marker of this ListHypernodeTypesRequest.
        :type marker: str
        """
        self._marker = marker

    @property
    def limit(self):
        r"""Gets the limit of this ListHypernodeTypesRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :return: The limit of this ListHypernodeTypesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListHypernodeTypesRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :param limit: The limit of this ListHypernodeTypesRequest.
        :type limit: int
        """
        self._limit = limit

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
        if not isinstance(other, ListHypernodeTypesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
