# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowCoreSpaceNumsByTagsRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'without_any_tag': 'bool',
        'tags': 'list[CoreSpaceTagValuesForTMS]',
        'matches': 'list[CoreSpaceTagForTMS]',
        'tags_any': 'list[CoreSpaceTagValuesForTMS]',
        'not_tags': 'list[CoreSpaceTagValuesForTMS]',
        'not_tags_any': 'list[CoreSpaceTagValuesForTMS]'
    }

    attribute_map = {
        'without_any_tag': 'without_any_tag',
        'tags': 'tags',
        'matches': 'matches',
        'tags_any': 'tags_any',
        'not_tags': 'not_tags',
        'not_tags_any': 'not_tags_any'
    }

    def __init__(self, without_any_tag=None, tags=None, matches=None, tags_any=None, not_tags=None, not_tags_any=None):
        r"""ShowCoreSpaceNumsByTagsRequestBody

        The model defined in huaweicloud sdk

        :param without_any_tag: **参数解释：** 不包含任意一个标签，该字段为true时查询所有不带标签的资源，此时忽略 “tags”、“tags_any”、“not_tags”、“not_tags_any”字段。 **约束限制：** 不涉及。 **取值范围：** - true：不包含任意一个标签，查询所有不带标签的资源 - false：不限制标签过滤 **默认取值：** 不涉及。 
        :type without_any_tag: bool
        :param tags: **参数解释：** 包含标签。 最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回包含所有标签的资源列表，key之间是与的关系，key-value结构中value是或的关系。 无tag过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        :param matches: **参数解释：** 标签键值匹配规则，最多包含20个key，每个key对应的value可以为空数组但结构体不能缺失。key之间是与的关系，key-value结构中value是或的关系。无matches过滤条件时返回全量数据。 当matches和tags同时存在时，表示获取同时满足matches和tags的资源。 **约束限制：** Key不能重复，同一个key中values不能重复。 
        :type matches: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagForTMS`]
        :param tags_any: **参数解释：** 包含任意标签。最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回包含标签的资源列表，key之间是或的关系，key-value结构中value是或的关系。 无过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 
        :type tags_any: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        :param not_tags: **参数解释：** 不包含标签。 最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回不包含标签的资源列表，key之间是与的关系，key-value结构中value是或的关系。 无过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 
        :type not_tags: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        :param not_tags_any: **参数解释：** 不包含任意标签。 最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回不包含标签的资源列表，key之间是或的关系，key-value结构中value是或的关系。 无过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 
        :type not_tags_any: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        """
        
        

        self._without_any_tag = None
        self._tags = None
        self._matches = None
        self._tags_any = None
        self._not_tags = None
        self._not_tags_any = None
        self.discriminator = None

        if without_any_tag is not None:
            self.without_any_tag = without_any_tag
        if tags is not None:
            self.tags = tags
        if matches is not None:
            self.matches = matches
        if tags_any is not None:
            self.tags_any = tags_any
        if not_tags is not None:
            self.not_tags = not_tags
        if not_tags_any is not None:
            self.not_tags_any = not_tags_any

    @property
    def without_any_tag(self):
        r"""Gets the without_any_tag of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 不包含任意一个标签，该字段为true时查询所有不带标签的资源，此时忽略 “tags”、“tags_any”、“not_tags”、“not_tags_any”字段。 **约束限制：** 不涉及。 **取值范围：** - true：不包含任意一个标签，查询所有不带标签的资源 - false：不限制标签过滤 **默认取值：** 不涉及。 

        :return: The without_any_tag of this ShowCoreSpaceNumsByTagsRequestBody.
        :rtype: bool
        """
        return self._without_any_tag

    @without_any_tag.setter
    def without_any_tag(self, without_any_tag):
        r"""Sets the without_any_tag of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 不包含任意一个标签，该字段为true时查询所有不带标签的资源，此时忽略 “tags”、“tags_any”、“not_tags”、“not_tags_any”字段。 **约束限制：** 不涉及。 **取值范围：** - true：不包含任意一个标签，查询所有不带标签的资源 - false：不限制标签过滤 **默认取值：** 不涉及。 

        :param without_any_tag: The without_any_tag of this ShowCoreSpaceNumsByTagsRequestBody.
        :type without_any_tag: bool
        """
        self._without_any_tag = without_any_tag

    @property
    def tags(self):
        r"""Gets the tags of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 包含标签。 最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回包含所有标签的资源列表，key之间是与的关系，key-value结构中value是或的关系。 无tag过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 

        :return: The tags of this ShowCoreSpaceNumsByTagsRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 包含标签。 最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回包含所有标签的资源列表，key之间是与的关系，key-value结构中value是或的关系。 无tag过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 

        :param tags: The tags of this ShowCoreSpaceNumsByTagsRequestBody.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        """
        self._tags = tags

    @property
    def matches(self):
        r"""Gets the matches of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 标签键值匹配规则，最多包含20个key，每个key对应的value可以为空数组但结构体不能缺失。key之间是与的关系，key-value结构中value是或的关系。无matches过滤条件时返回全量数据。 当matches和tags同时存在时，表示获取同时满足matches和tags的资源。 **约束限制：** Key不能重复，同一个key中values不能重复。 

        :return: The matches of this ShowCoreSpaceNumsByTagsRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagForTMS`]
        """
        return self._matches

    @matches.setter
    def matches(self, matches):
        r"""Sets the matches of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 标签键值匹配规则，最多包含20个key，每个key对应的value可以为空数组但结构体不能缺失。key之间是与的关系，key-value结构中value是或的关系。无matches过滤条件时返回全量数据。 当matches和tags同时存在时，表示获取同时满足matches和tags的资源。 **约束限制：** Key不能重复，同一个key中values不能重复。 

        :param matches: The matches of this ShowCoreSpaceNumsByTagsRequestBody.
        :type matches: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagForTMS`]
        """
        self._matches = matches

    @property
    def tags_any(self):
        r"""Gets the tags_any of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 包含任意标签。最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回包含标签的资源列表，key之间是或的关系，key-value结构中value是或的关系。 无过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 

        :return: The tags_any of this ShowCoreSpaceNumsByTagsRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        """
        return self._tags_any

    @tags_any.setter
    def tags_any(self, tags_any):
        r"""Sets the tags_any of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 包含任意标签。最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回包含标签的资源列表，key之间是或的关系，key-value结构中value是或的关系。 无过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 

        :param tags_any: The tags_any of this ShowCoreSpaceNumsByTagsRequestBody.
        :type tags_any: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        """
        self._tags_any = tags_any

    @property
    def not_tags(self):
        r"""Gets the not_tags of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 不包含标签。 最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回不包含标签的资源列表，key之间是与的关系，key-value结构中value是或的关系。 无过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 

        :return: The not_tags of this ShowCoreSpaceNumsByTagsRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        """
        return self._not_tags

    @not_tags.setter
    def not_tags(self, not_tags):
        r"""Sets the not_tags of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 不包含标签。 最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回不包含标签的资源列表，key之间是与的关系，key-value结构中value是或的关系。 无过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 

        :param not_tags: The not_tags of this ShowCoreSpaceNumsByTagsRequestBody.
        :type not_tags: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        """
        self._not_tags = not_tags

    @property
    def not_tags_any(self):
        r"""Gets the not_tags_any of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 不包含任意标签。 最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回不包含标签的资源列表，key之间是或的关系，key-value结构中value是或的关系。 无过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 

        :return: The not_tags_any of this ShowCoreSpaceNumsByTagsRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        """
        return self._not_tags_any

    @not_tags_any.setter
    def not_tags_any(self, not_tags_any):
        r"""Sets the not_tags_any of this ShowCoreSpaceNumsByTagsRequestBody.

        **参数解释：** 不包含任意标签。 最多包含20个key，每个key下面的value最多20个，每个key对应的value可以为空数组但结构体不能缺失。 结果返回不包含标签的资源列表，key之间是或的关系，key-value结构中value是或的关系。 无过滤条件时返回全量数据。 **约束限制：** Key不能重复，同一个key中values不能重复。 

        :param not_tags_any: The not_tags_any of this ShowCoreSpaceNumsByTagsRequestBody.
        :type not_tags_any: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagValuesForTMS`]
        """
        self._not_tags_any = not_tags_any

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
        if not isinstance(other, ShowCoreSpaceNumsByTagsRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
