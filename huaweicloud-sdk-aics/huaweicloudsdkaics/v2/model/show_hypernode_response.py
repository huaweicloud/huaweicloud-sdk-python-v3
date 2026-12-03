# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowHypernodeResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'created_at': 'datetime',
        'availability_zone_id': 'str',
        'cluster_id': 'str',
        'hyper_group_id': 'str',
        'hypernode_id': 'str',
        'hypernode_image_id': 'str',
        'hypernode_type': 'str',
        'name': 'str',
        'market_info': 'HypernodeResponseBodyMarketInfo',
        'status': 'str',
        'frozen_status': 'list[str]',
        'tags': 'list[TagKv]',
        'updated_at': 'datetime',
        'arch': 'ArchEnum',
        'generation': 'GenerationEnum',
        'metadata': 'list[Metadata]'
    }

    attribute_map = {
        'created_at': 'created_at',
        'availability_zone_id': 'availability_zone_id',
        'cluster_id': 'cluster_id',
        'hyper_group_id': 'hyper_group_id',
        'hypernode_id': 'hypernode_id',
        'hypernode_image_id': 'hypernode_image_id',
        'hypernode_type': 'hypernode_type',
        'name': 'name',
        'market_info': 'market_info',
        'status': 'status',
        'frozen_status': 'frozen_status',
        'tags': 'tags',
        'updated_at': 'updated_at',
        'arch': 'arch',
        'generation': 'generation',
        'metadata': 'metadata'
    }

    def __init__(self, created_at=None, availability_zone_id=None, cluster_id=None, hyper_group_id=None, hypernode_id=None, hypernode_image_id=None, hypernode_type=None, name=None, market_info=None, status=None, frozen_status=None, tags=None, updated_at=None, arch=None, generation=None, metadata=None):
        r"""ShowHypernodeResponse

        The model defined in huaweicloud sdk

        :param created_at: **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type created_at: datetime
        :param availability_zone_id: **参数解释**: 可用区标识。 **取值范围**: 长度1-256，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type availability_zone_id: str
        :param cluster_id: **参数解释**: 集群唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type cluster_id: str
        :param hyper_group_id: **参数解释**: 超节点组唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type hyper_group_id: str
        :param hypernode_id: **参数解释**: 超节点唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type hypernode_id: str
        :param hypernode_image_id: **参数解释**: 超节点镜像ID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type hypernode_image_id: str
        :param hypernode_type: **参数解释**: 超节点规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type hypernode_type: str
        :param name: **参数解释**: 超节点名称。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type name: str
        :param market_info: 
        :type market_info: :class:`huaweicloudsdkaics.v2.HypernodeResponseBodyMarketInfo`
        :param status: **参数解释**: 超节点状态。 **取值范围**:  - PROVISIONING: 超节点创建请求已被接受，但是仍在创建过程中。 - ACTIVE: 超节点处于活动状态，其资源可被使用。 - ERROR: 超节点创建失败。 - TERMINATING: 超节点资源释放中。 - TERMINATED: 超节点资源已经被释放，其资源不再可用。 - TERMINATE_ERROR: 超节点资源释放失败。 
        :type status: str
        :param frozen_status: **参数解释**: 冻结状态，非冻结状态时，此状态值为空。 **取值范围**: - ARREAR,DELETABLE: 超节点处于欠费冻结可删除状态。 - POLICE,UNDELETABLE: 超节点处于公安冻结不可删除状态。 - ILLEGAL,DELETABLE: 超节点处于违规冻结可删除状态。 - VERIFY,DELETABLE: 超节点处于未实名冻结可删除状态。 
        :type frozen_status: list[str]
        :param tags: **参数解释**: 租户标签。 **取值范围**: 标签数量为0-20。 
        :type tags: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        :param updated_at: **参数解释**: 资源或操作的更新时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type updated_at: datetime
        :param arch: 
        :type arch: :class:`huaweicloudsdkaics.v2.ArchEnum`
        :param generation: 
        :type generation: :class:`huaweicloudsdkaics.v2.GenerationEnum`
        :param metadata: **参数解释**: 超节点元数据。 **取值范围**: 元数据数量为0-80。 
        :type metadata: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        
        super().__init__()

        self._created_at = None
        self._availability_zone_id = None
        self._cluster_id = None
        self._hyper_group_id = None
        self._hypernode_id = None
        self._hypernode_image_id = None
        self._hypernode_type = None
        self._name = None
        self._market_info = None
        self._status = None
        self._frozen_status = None
        self._tags = None
        self._updated_at = None
        self._arch = None
        self._generation = None
        self._metadata = None
        self.discriminator = None

        if created_at is not None:
            self.created_at = created_at
        if availability_zone_id is not None:
            self.availability_zone_id = availability_zone_id
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if hyper_group_id is not None:
            self.hyper_group_id = hyper_group_id
        if hypernode_id is not None:
            self.hypernode_id = hypernode_id
        if hypernode_image_id is not None:
            self.hypernode_image_id = hypernode_image_id
        if hypernode_type is not None:
            self.hypernode_type = hypernode_type
        if name is not None:
            self.name = name
        if market_info is not None:
            self.market_info = market_info
        if status is not None:
            self.status = status
        if frozen_status is not None:
            self.frozen_status = frozen_status
        if tags is not None:
            self.tags = tags
        if updated_at is not None:
            self.updated_at = updated_at
        if arch is not None:
            self.arch = arch
        if generation is not None:
            self.generation = generation
        if metadata is not None:
            self.metadata = metadata

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowHypernodeResponse.

        **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The created_at of this ShowHypernodeResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowHypernodeResponse.

        **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param created_at: The created_at of this ShowHypernodeResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def availability_zone_id(self):
        r"""Gets the availability_zone_id of this ShowHypernodeResponse.

        **参数解释**: 可用区标识。 **取值范围**: 长度1-256，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The availability_zone_id of this ShowHypernodeResponse.
        :rtype: str
        """
        return self._availability_zone_id

    @availability_zone_id.setter
    def availability_zone_id(self, availability_zone_id):
        r"""Sets the availability_zone_id of this ShowHypernodeResponse.

        **参数解释**: 可用区标识。 **取值范围**: 长度1-256，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param availability_zone_id: The availability_zone_id of this ShowHypernodeResponse.
        :type availability_zone_id: str
        """
        self._availability_zone_id = availability_zone_id

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ShowHypernodeResponse.

        **参数解释**: 集群唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The cluster_id of this ShowHypernodeResponse.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ShowHypernodeResponse.

        **参数解释**: 集群唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param cluster_id: The cluster_id of this ShowHypernodeResponse.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def hyper_group_id(self):
        r"""Gets the hyper_group_id of this ShowHypernodeResponse.

        **参数解释**: 超节点组唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The hyper_group_id of this ShowHypernodeResponse.
        :rtype: str
        """
        return self._hyper_group_id

    @hyper_group_id.setter
    def hyper_group_id(self, hyper_group_id):
        r"""Sets the hyper_group_id of this ShowHypernodeResponse.

        **参数解释**: 超节点组唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param hyper_group_id: The hyper_group_id of this ShowHypernodeResponse.
        :type hyper_group_id: str
        """
        self._hyper_group_id = hyper_group_id

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this ShowHypernodeResponse.

        **参数解释**: 超节点唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The hypernode_id of this ShowHypernodeResponse.
        :rtype: str
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this ShowHypernodeResponse.

        **参数解释**: 超节点唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param hypernode_id: The hypernode_id of this ShowHypernodeResponse.
        :type hypernode_id: str
        """
        self._hypernode_id = hypernode_id

    @property
    def hypernode_image_id(self):
        r"""Gets the hypernode_image_id of this ShowHypernodeResponse.

        **参数解释**: 超节点镜像ID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The hypernode_image_id of this ShowHypernodeResponse.
        :rtype: str
        """
        return self._hypernode_image_id

    @hypernode_image_id.setter
    def hypernode_image_id(self, hypernode_image_id):
        r"""Sets the hypernode_image_id of this ShowHypernodeResponse.

        **参数解释**: 超节点镜像ID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param hypernode_image_id: The hypernode_image_id of this ShowHypernodeResponse.
        :type hypernode_image_id: str
        """
        self._hypernode_image_id = hypernode_image_id

    @property
    def hypernode_type(self):
        r"""Gets the hypernode_type of this ShowHypernodeResponse.

        **参数解释**: 超节点规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The hypernode_type of this ShowHypernodeResponse.
        :rtype: str
        """
        return self._hypernode_type

    @hypernode_type.setter
    def hypernode_type(self, hypernode_type):
        r"""Sets the hypernode_type of this ShowHypernodeResponse.

        **参数解释**: 超节点规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param hypernode_type: The hypernode_type of this ShowHypernodeResponse.
        :type hypernode_type: str
        """
        self._hypernode_type = hypernode_type

    @property
    def name(self):
        r"""Gets the name of this ShowHypernodeResponse.

        **参数解释**: 超节点名称。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The name of this ShowHypernodeResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ShowHypernodeResponse.

        **参数解释**: 超节点名称。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param name: The name of this ShowHypernodeResponse.
        :type name: str
        """
        self._name = name

    @property
    def market_info(self):
        r"""Gets the market_info of this ShowHypernodeResponse.

        :return: The market_info of this ShowHypernodeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.HypernodeResponseBodyMarketInfo`
        """
        return self._market_info

    @market_info.setter
    def market_info(self, market_info):
        r"""Sets the market_info of this ShowHypernodeResponse.

        :param market_info: The market_info of this ShowHypernodeResponse.
        :type market_info: :class:`huaweicloudsdkaics.v2.HypernodeResponseBodyMarketInfo`
        """
        self._market_info = market_info

    @property
    def status(self):
        r"""Gets the status of this ShowHypernodeResponse.

        **参数解释**: 超节点状态。 **取值范围**:  - PROVISIONING: 超节点创建请求已被接受，但是仍在创建过程中。 - ACTIVE: 超节点处于活动状态，其资源可被使用。 - ERROR: 超节点创建失败。 - TERMINATING: 超节点资源释放中。 - TERMINATED: 超节点资源已经被释放，其资源不再可用。 - TERMINATE_ERROR: 超节点资源释放失败。 

        :return: The status of this ShowHypernodeResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ShowHypernodeResponse.

        **参数解释**: 超节点状态。 **取值范围**:  - PROVISIONING: 超节点创建请求已被接受，但是仍在创建过程中。 - ACTIVE: 超节点处于活动状态，其资源可被使用。 - ERROR: 超节点创建失败。 - TERMINATING: 超节点资源释放中。 - TERMINATED: 超节点资源已经被释放，其资源不再可用。 - TERMINATE_ERROR: 超节点资源释放失败。 

        :param status: The status of this ShowHypernodeResponse.
        :type status: str
        """
        self._status = status

    @property
    def frozen_status(self):
        r"""Gets the frozen_status of this ShowHypernodeResponse.

        **参数解释**: 冻结状态，非冻结状态时，此状态值为空。 **取值范围**: - ARREAR,DELETABLE: 超节点处于欠费冻结可删除状态。 - POLICE,UNDELETABLE: 超节点处于公安冻结不可删除状态。 - ILLEGAL,DELETABLE: 超节点处于违规冻结可删除状态。 - VERIFY,DELETABLE: 超节点处于未实名冻结可删除状态。 

        :return: The frozen_status of this ShowHypernodeResponse.
        :rtype: list[str]
        """
        return self._frozen_status

    @frozen_status.setter
    def frozen_status(self, frozen_status):
        r"""Sets the frozen_status of this ShowHypernodeResponse.

        **参数解释**: 冻结状态，非冻结状态时，此状态值为空。 **取值范围**: - ARREAR,DELETABLE: 超节点处于欠费冻结可删除状态。 - POLICE,UNDELETABLE: 超节点处于公安冻结不可删除状态。 - ILLEGAL,DELETABLE: 超节点处于违规冻结可删除状态。 - VERIFY,DELETABLE: 超节点处于未实名冻结可删除状态。 

        :param frozen_status: The frozen_status of this ShowHypernodeResponse.
        :type frozen_status: list[str]
        """
        self._frozen_status = frozen_status

    @property
    def tags(self):
        r"""Gets the tags of this ShowHypernodeResponse.

        **参数解释**: 租户标签。 **取值范围**: 标签数量为0-20。 

        :return: The tags of this ShowHypernodeResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ShowHypernodeResponse.

        **参数解释**: 租户标签。 **取值范围**: 标签数量为0-20。 

        :param tags: The tags of this ShowHypernodeResponse.
        :type tags: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        """
        self._tags = tags

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ShowHypernodeResponse.

        **参数解释**: 资源或操作的更新时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The updated_at of this ShowHypernodeResponse.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ShowHypernodeResponse.

        **参数解释**: 资源或操作的更新时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param updated_at: The updated_at of this ShowHypernodeResponse.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    @property
    def arch(self):
        r"""Gets the arch of this ShowHypernodeResponse.

        :return: The arch of this ShowHypernodeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.ArchEnum`
        """
        return self._arch

    @arch.setter
    def arch(self, arch):
        r"""Sets the arch of this ShowHypernodeResponse.

        :param arch: The arch of this ShowHypernodeResponse.
        :type arch: :class:`huaweicloudsdkaics.v2.ArchEnum`
        """
        self._arch = arch

    @property
    def generation(self):
        r"""Gets the generation of this ShowHypernodeResponse.

        :return: The generation of this ShowHypernodeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.GenerationEnum`
        """
        return self._generation

    @generation.setter
    def generation(self, generation):
        r"""Sets the generation of this ShowHypernodeResponse.

        :param generation: The generation of this ShowHypernodeResponse.
        :type generation: :class:`huaweicloudsdkaics.v2.GenerationEnum`
        """
        self._generation = generation

    @property
    def metadata(self):
        r"""Gets the metadata of this ShowHypernodeResponse.

        **参数解释**: 超节点元数据。 **取值范围**: 元数据数量为0-80。 

        :return: The metadata of this ShowHypernodeResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this ShowHypernodeResponse.

        **参数解释**: 超节点元数据。 **取值范围**: 元数据数量为0-80。 

        :param metadata: The metadata of this ShowHypernodeResponse.
        :type metadata: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        self._metadata = metadata

    def to_dict(self):
        import warnings
        warnings.warn("ShowHypernodeResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ShowHypernodeResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
